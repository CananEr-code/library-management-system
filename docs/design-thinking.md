# Design thinking

The original team used design-thinking tools. The following is an illustrative reconstruction of how those principles can inform this simple implementation, not a record of the original research.

| Stage | Proposed activity | Design implication |
|---|---|---|
| Empathize | Consider student and librarian needs | Make finding and tracking books straightforward |
| Define | Frame the problem: users need to know whether a book is available | Show availability in every listing |
| Ideate | Compare menus, search and manual records | Choose a short numbered menu and keyword search |
| Prototype | Implement the main borrowing workflow | Use Python and local JSON storage |
| Test | Try adding, finding, borrowing and returning a book | Check valid and invalid state transitions |

## Example user journey

A librarian adds a book. A student asks for it. The librarian searches by author, checks availability and borrows it using its ID. On return, the book becomes available again.

## Future usability check

Ask a volunteer to complete this journey without assistance; record errors and confusing menu labels, then revise the interface. This is a proposed activity, not a completed study.
