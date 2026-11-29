*** XPGN Generator ***

This is a python script to generate XPGN (eXpressive PGN) files from PGN (Portable Game Notation).

XPGN is a JSON format file with the following fields for each game position:

      fen: a FEN string describing the current position,
      check: true if a king is in check,
      cp: centipawn engine eval,
      mate: true if mate,
      best: UCI string of the best move in the current position,
      bestSan: SAN string of the best move in the current position,
      shallowCp: centipawn engine eval on shallow setting (to compare with cp),
      shallowBest: UCI string of the shallowly calculated best move in the current position,
      shallowBestSan: SAN string of the shallowly calculated best move in the current position,
      shallowRegretCp: difference between cp and shallowCp (in centipawns),
      white: an array representing current number of white pawns, knights, bishops, rooks, and queens in the current position     
      black: same as above but for black 
      whiteKing: a JSON object expressing the following aspects of king safety:
            rank: present king rank, 
            shield: friendly pawns directly in front of the king,
            open: how many of king's file and neighboring files currently lack pawn cover
            near: see white/black fields above - this is similar but counts only enemy pieces two squares away from the king
      blackKing: same as above but for black,
      san: SAN string of current move,
      uci: UCI string of current move,
      playedCp: centipawn eval of the result of the played(current) move,

The idea behind these additions to the PGN format is to facilitate derivation of points of possible interest in a game based on
"human" factors such as material imblanace, king safety, and disagreements between engine evals at different settings that could
be suggestive of tactically complex situations.

Running main.py will convert any pgn file in INPUT_DIR (defined in config.py) to a corresponding xpgn.json file in OUTPUT_DIR.

Consult config.py for other options.


