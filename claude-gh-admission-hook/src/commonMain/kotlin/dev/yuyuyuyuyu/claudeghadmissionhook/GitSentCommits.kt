package dev.yuyuyuyuyu.claudeghadmissionhook

private val COMMIT_ADDERS =
    listOf(
        "commit",
        "merge",
        "cherry-pick",
        "revert",
        "am",
        "pull",
        "reset",
        "update-ref",
        "filter-branch",
        "fast-import",
        "replay",
    )
private val BRANCH_FORCE_FLAGS = listOf("-f", "--force", "-C")
private const val WHOLE_TREE = ":/"
private const val MISSING = " missing"
private const val SHOWN_COMMITS = 3

private class EmptyCommit(
    val name: String,
    val subject: String,
)

fun checkBranchChanges(
    name: String,
    rest: List<Token>,
) = checkSwitch(name, rest) ?: checkAddedCommits(name, rest)

fun checkAddedCommits(
    name: String,
    rest: List<Token>,
) = when {
    name in COMMIT_ADDERS -> {
        Verdict.AddsCommits("may add commits to a branch with `git $name`")
    }

    name == "branch" && matched(flagNames(rest), BRANCH_FORCE_FLAGS) != null -> {
        Verdict.AddsCommits("may move a branch to other commits with `git branch`")
    }

    else -> {
        null
    }
}

fun checkSentCommits(
    push: Push,
    pairs: List<Pair<String, String>>,
    directory: String?,
): Verdict? =
    try {
        val settings = Settings(pairs)
        val remote = push.remote ?: remoteOf(settings, currentBranch(push, directory))
        val sources = sources(push, settings, remote)
        if (sources.isEmpty()) null else denyEmptyCommits(push, sources, remote, directory)
    } catch (unanswered: Unanswered) {
        Verdict.Deny(
            "`git push` is let through only after this hook has made sure that it sends no empty commit, and that " +
                "could not be done: `git` ${unanswered.failure}.",
        )
    }

private fun sources(
    push: Push,
    settings: Settings,
    remote: String,
): List<String> {
    val configured = settings.all("remote.$remote.push")
    val refspecs =
        when {
            !push.bare -> push.refspecs
            configured.isNotEmpty() -> configured
            settings.last("push.default")?.lowercase() == "nothing" -> emptyList()
            else -> listOf("HEAD")
        }
    return refspecs.map { it.removePrefix("+").substringBefore(':') }.filter { it.isNotEmpty() }
}

private fun denyEmptyCommits(
    push: Push,
    sources: List<String>,
    remote: String,
    directory: String?,
): Verdict? {
    val revisions = (sources + "--not" + tipsOnTheRemote(push, remote, directory)).joinToString("\n")
    val sent =
        lines(
            git(
                push,
                listOf("rev-list", "--stdin", "--no-merges", "--no-commit-header", "--format=%H%x09%s"),
                directory,
                input = revisions,
            ),
        )
    val changing =
        lines(
            git(
                push,
                listOf("rev-list", "--stdin", "--no-merges", "--full-history", "--", WHOLE_TREE),
                directory,
                input = revisions,
            ),
        ).toSet()
    val empty =
        sent
            .map { EmptyCommit(name = it.substringBefore('\t'), subject = it.substringAfter('\t', "")) }
            .filter { it.name !in changing }
    return if (empty.isEmpty()) null else Verdict.Deny(denial(empty))
}

private fun tipsOnTheRemote(
    push: Push,
    remote: String,
    directory: String?,
): List<String> {
    val advertised =
        lines(git(push, listOf("ls-remote", remote), directory))
            .map { it.substringBefore('\t') }
            .distinct()
    if (advertised.isEmpty()) return emptyList()
    return lines(
        git(push, listOf("cat-file", "--batch-check=%(objectname)"), directory, input = advertised.joinToString("\n")),
    ).filter { !it.endsWith(MISSING) }
}

private fun git(
    push: Push,
    arguments: List<String>,
    directory: String?,
    input: String? = null,
): String {
    val answer = run("git", push.globals + arguments, directory, input = input)
    if (answer.status != 0) throw Unanswered(answer.failure())
    return answer.stdout
}

private fun lines(output: String) = output.split('\n').map { it.removeSuffix("\r") }.filter { it.isNotEmpty() }

private fun denial(empty: List<EmptyCommit>): String {
    val shown = empty.take(SHOWN_COMMITS).joinToString(", ") { "${it.name.take(12)} (${it.subject})" }
    val more = if (empty.size > SHOWN_COMMITS) " and ${empty.size - SHOWN_COMMITS} more" else ""
    return "`git push` would send an empty commit, one that changes no file: $shown$more. An empty commit may not " +
        "be pushed. Take it off the branch, as with `git rebase --no-keep-empty --force-rebase BASE`, and push " +
        "again. If it was made to start CI again, ask the user to rerun CI instead."
}
