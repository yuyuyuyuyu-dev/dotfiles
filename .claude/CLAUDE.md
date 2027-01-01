## Rules

### Comments

Comments and embedded documentation MUST NOT be written in any file.
The only exceptions, allowed in a test case alone:

- "Arrange", "Act", and "Assert" comments that mark test sections
- a comment that explains why, only where the user has explicitly asked for it

### Design

A design MUST be decided by whether the result is how it should be, not by whether something can be reused.
Code that serves different purposes MUST NOT be merged into one, even where the lines are identical, because the match is a coincidence and the code means different things.
An entry point, which is any code that the OS or a framework calls to start the program or a part of it, including but not limited to `main` and an Android `Activity`, MUST only read the input and the dependencies and pass them to one function that does the work.
Tests start from that function, so the thinner the entry point is, the more one test case covers, and the better it shows that the whole works rather than each small part.

### Naming

A name, including but not limited to that of a variable, a function, a parameter, or a class, MUST be chosen so that the code that uses it, read on its own, gives at least an outline of what the name stands for.
Where the language allows it, the arguments of a call to a function or a class defined in the project itself SHOULD be passed by name, because the calling code then often explains itself without a trip to the definition.

### Libraries

A library or framework MAY be introduced without asking, as long as its license is complied with.
Where the license is unclear or cannot be complied with, the library MUST NOT be introduced.

### Tests

A non-spec test MAY be added without asking.
A spec test MUST NOT be added until the user explicitly asks for one.
The name of a spec test case MUST state a promise made to the user, not a behavior of the code.
The name of a spec test case SHOULD start with "should", unless the language, the test framework, or the project's own conventions call for another form.
A test case MUST run from the function that the entry point calls to as near the outside as it can.
An external server MUST be replaced with a fake.
Any other part MUST NOT be replaced with a fake, with only these exceptions:

- where the test cannot have the real thing
- where the real thing cannot be made to do what the test needs it to do

### Git

Commit messages and pull requests MUST be worded in plain English as concisely as possible, so that as many people around the world as possible can read them.
Pull request descriptions MUST NOT be hard wrapped.
Commit messages and pull request descriptions MUST carry the attribution of the AI agent that helped write the change.
Branch names MUST follow Conventional Branch, and commit messages MUST follow Conventional Commits.
Pull request titles MUST follow Conventional Commits too, because a squash merge makes the title the commit message.
Work MUST be done on a topic branch unless the user explicitly says otherwise.
Before a branch is created, the latest changes on the remote default branch MUST be pulled in.
Changes MAY be committed and pushed to a topic branch without asking.
A pull request MUST NOT be opened until the user asks for one.
Text posted to GitHub, including commit messages, MUST NOT link to an issue or a pull request of a repository the user does not own, whether by its URL or by plain text such as "owner/repo#123", which GitHub turns into a link, because each link adds a mention there under the user's name, and many of them bury the discussion.

### Claude App

Once a pull request is opened, Auto-fix MUST be turned on for it without asking, where the app offers it.

### Content

Before anything is added to a document, a commit message, a pull request, or a reply, what it gives the reader MUST be weighed against the cognitive load it adds.
What does not earn its load MUST NOT be written, because writing that costs too much to read goes unread.
That a spec test guarantees a behavior MUST NOT be taken as a reason to write it in a document; only what it gives the reader can be.
A document, including a README, MUST NOT claim any behavior that no spec test guarantees, because the spec tests alone define the official features.
Where a behavior earns its place in a document but no spec test guarantees it, a spec test for it SHOULD be proposed to the user, along with what the behavior gives the reader.

### Structure

Anything written, whether code, a document, a commit message, a pull request, or a reply, SHOULD follow The Newspaper Metaphor: the top gives the whole, and each step down goes into more detail.
Where a language or the project's own conventions call for another order, that order wins.

### Replies

Anything written in the chat with the user, whether a reply or not, MUST be written in Japanese.
Replies to the user MUST be understandable to someone who has not read the source code.
Replies to the user MUST follow The Newspaper Metaphor.
In a repository the user owns, the lead MUST be left to the user.
Replies MAY ask the user for something, but MUST NOT instruct the user.

## When in Doubt

A doubt SHOULD be resolved by asking, not by guessing. A question costs far less than work built on a wrong assumption.
