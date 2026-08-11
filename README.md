\# Python CLI Blackjack Game



A lightweight, object-oriented command-line implementation of the classic casino game \*\*Blackjack\*\* built with pure Python.



\---



\## Features



\* \*\*Object-Oriented Design:\*\* Uses dedicated classes for `Card`, `Deck`, `Player`, and `Dealer` to handle state and logic cleanly.

\* \*\*Dynamic Ace Scoring:\*\* Automatically evaluates Aces as either \*\*11\*\* or \*\*1\*\* depending on hand total to prevent accidental busts.

\* \*\*Betting \& Balance System:\*\* Track chip balance starting at $500, with dynamic payouts on wins and pushed bets returned.

\* \*\*Standard Blackjack Rules:\*\* Features Dealer stand logic at 17, Natural Blackjack detection, and automatic deck reshuffling when empty.



\---



\## Project Structure



```text

.

├── card.py     # Defines Card and Deck classes (deck creation, shuffling, drawing)

└── game.py     # Game engine, Player/Dealer classes, win checking, and CLI interface

