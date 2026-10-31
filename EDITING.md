Agents: Do all the items below except the ones marked as manual.

If there are no manual ones, do them all.

## Manual


## To do conditionally

@(persistent todos: do not remove) {

if len(01-genesis.pdf) != 600 pages:
	Look back in the git history and figure out which of the changes made
	today may have made the 'make genesis' output pdf change from 600 pages
	something else. This is an important invariant there and something you
	did carelessly changed it. Or it may have been me lol. Just figure out
	what it was, and either undo it or just print it to stdout if it was a
	change I asked for in the recent EDITING.md edits.

}

## To do now

Gen 4:15. he'll you like --> he'll kill you like 

Gen 5:27. There's a missing initial space inside the redactor text for " tyrant" in the ebook. Make it be there, and fix this is a way that ensures all other problems of this general form in the ebook will be fixed in the future in a non fragile way.

Gen 5:28. The \hphantom{} or whatever it is in the commentary isn't getting rendered properly in the ebook. Whenever you see this happening in the tex, the ebook should render \hphantom{} or \phantom{} in whatever way guarantees that the phantom text is *the same exact length as the text inside the macro's {} things* but invisible because the text inside there is the same exact color as whatever the background color is, in light or dark mode or other possible future modes. Fix this robustly in the ebook in a way that guarantees it'll also fix other problems of this form I haven't noticed yet.

Gen 6:8. Put two footnotes in the commentary, one on the heb for Noah and one on the heb for favor, each after the right parent ")", first footnote should say "Or NḤ." Second should say "Or ḤN."

Gen 38:15. she's whore -> she's a whore 
