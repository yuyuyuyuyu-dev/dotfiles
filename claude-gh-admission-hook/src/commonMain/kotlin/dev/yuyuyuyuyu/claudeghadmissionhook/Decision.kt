package dev.yuyuyuyuyu.claudeghadmissionhook

private const val ALIAS_DEPTH = 3
private const val DENY_NOTE =
    " GitHub access is read-only under this hook: every write is denied, and the only exceptions are " +
        "pushing a non-default branch, creating a draft pull request in a repository the user owns, editing a " +
        "draft pull request in a repository the user owns, creating a draft release and editing a draft " +
        "release. Pushing a non-default branch is let through, because a " +
        "pull request needs one, unless the push is forced, as after `git commit --amend`; a forced push and " +
        "the other exceptions are put to the user for approval instead. As commands, they are " +
        "$PUSH_COMMAND, " +
        "`gh pr create -R HOST/OWNER/REPO --draft --title TITLE` where OWNER is the user, " +
        "`gh pr edit NUMBER -R HOST/OWNER/REPO --body BODY` where OWNER is the user and NUMBER is an open " +
        "draft pull request, " +
        "`gh release create TAG --draft --title TITLE`, and " +
        "`gh release edit TAG -R HOST/OWNER/REPO --notes NOTES` where TAG is the tag the draft release was " +
        "created with. This is a permanent PreToolUse hook, not a transient failure: retrying the command, " +
        "or rewording or wrapping it to do the same thing, will not change the answer. Running the command " +
        "the way this reason says to, where it says so, is not such a rewording but what this hook asks " +
        "for. Ask the user to run it themselves if the write is genuinely needed. If the command only reads " +
        "and this denial looks like a fault in the hook, report that to the user instead of working around " +
        "it."

private class Denied(
    val reason: String,
    cause: Throwable? = null,
) : Exception(reason, cause)

class Decision(
    private val directory: String?,
) {
    private var unsettling: String? = null
    private var addingCommits: String? = null
    private val pushes = mutableListOf<Push>()
    private val approvals = mutableListOf<Verdict>()

    fun make(verdicts: List<Verdict>): Pair<String, String>? =
        try {
            follow(verdicts)
            judgePushes()
            ask()
        } catch (denied: Denied) {
            "deny" to denied.reason + DENY_NOTE
        }

    private fun follow(verdicts: List<Verdict>) {
        var aliases = file(verdicts)
        var rounds = 0
        while (aliases.isNotEmpty()) {
            unsettling?.let { throw Denied(stale(it)) }
            rounds += 1
            if (rounds > ALIAS_DEPTH) {
                throw Denied(
                    "A git alias in this command leads to more aliases than this hook follows, so what it " +
                        "would run cannot be determined.",
                )
            }
            aliases = file(aliases.flatMap { resolveOrDeny(it) }.flatMap { checkCommand(it, 0) })
        }
    }

    private fun resolveOrDeny(alias: Alias) =
        try {
            resolve(alias, directory)
        } catch (unresolved: Unresolved) {
            throw Denied(unresolved.reason, unresolved)
        }

    private fun file(verdicts: List<Verdict>): List<Alias> {
        val aliases = mutableListOf<Alias>()
        for (verdict in verdicts) {
            when (verdict) {
                is Verdict.Deny -> throw Denied(verdict.reason)
                is Verdict.Unsettling -> unsettling = unsettling ?: verdict.what
                is Verdict.AddsCommits -> addingCommits = addingCommits ?: verdict.what
                is Verdict.PassIfPushLeavesTags -> pushes += verdict.push
                is Verdict.PassIfNotAlias -> aliases += verdict.alias
                else -> approvals += verdict
            }
        }
        return aliases
    }

    private fun judgePushes() {
        val verdicts = blockedPushes()?.let { listOf(Verdict.Deny(it)) } ?: pushes.mapNotNull { judge(it, directory) }
        verdicts.filterIsInstance<Verdict.Deny>().firstOrNull()?.let { throw Denied(it.reason) }
        approvals += verdicts
    }

    private fun blockedPushes() =
        if (pushes.isEmpty()) {
            null
        } else {
            unsettling?.let { stale(it) } ?: addingCommits?.let { unseen(it) }
        }

    private fun ask(): Pair<String, String>? {
        val reasons = mutableListOf<String>()
        for (approval in approvals) {
            when (val settled = settle(approval)) {
                is Verdict.Deny -> throw Denied(settled.reason)
                is Verdict.Ask -> if (settled.reason !in reasons) reasons += settled.reason
                else -> Unit
            }
        }
        return if (reasons.isEmpty()) null else "ask" to reasons.joinToString(" ")
    }

    private fun settle(approval: Verdict) =
        when (approval) {
            is Verdict.AskIfOwnRepository -> judge(approval.newPullRequest)
            is Verdict.AskIfDraftPullRequest -> judge(approval.pullRequest)
            is Verdict.AskIfDraftRelease -> judge(approval.release)
            else -> approval
        }

    private fun stale(what: String) =
        "`git push` and git commands that may be aliases are let through only after this hook has looked at " +
            "the git configuration they would run under and the branch that is checked out, and this command " +
            "also $what, so either could be another one by the time they run. Run the git command in a call of " +
            "its own."

    private fun unseen(what: String) =
        "`git push` is let through only after this hook has looked at the commits it would send, and this " +
            "command also $what, so those commits are not there yet when this hook looks. Run `git push` in a " +
            "call of its own."
}
