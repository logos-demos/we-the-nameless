
The following invariants should be checked for the `make $book` subset builds, for all values of `$book` with a heading below. (i.e., `make genesis`, `make exodus`, etc.). If a book does not yet have a heading below, it doesn't yet have any invariants that need to be checked prior to publication.

## Genesis

@(persistent todos: do not remove) {

if len(01-genesis.pdf) != 600 pages:
	Look back in the git history and figure out which of the changes made
	today may have made the 'make genesis' output pdf change from 600 pages
	something else. This is an important invariant there and something you
	did carelessly changed it. Or it may have been me lol. Just figure out
	what it was, and either undo it or just print it to stdout if it was a
	change I asked for in the recent EDITING.md edits.

}

Gen 1:14. Footnote 4 in Gen 1, i.e., the big "So it seems like the moon and girls are related somehow." footnote should be on its own page in lite book mode, unbroken.

Gen 1:14. Footnotes 5-14 in Gen 1, i.e., the ten "Translator's Note:" footnotes, should all be on the same page in lite book mode, unbroken.

Gen 19:38. Name him laughter should be on page 187.

Gen 1. The first page of Genesis 1 should be numbered 1; the opening book heading is unnumbered.

Gen Apocrypha. The final page should be numbered 587 and contain only \\textsl{(Narrator: A knowing silence elapses.)}, vertically centered, with the page number below and no running header. There should be no trailing blank page, and the total PDF page count should be even.

