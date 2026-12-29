set -eu
kicad-cli pcb export gerbers -l F.Cu,In1.Cu,In2.Cu,B.Cu,F.Mask,B.Mask,F.Paste,F.Silkscreen,B.Silkscreen,Edge.Cuts --check-zones -o ../plots/ OBC6B.kicad_pcb
kicad-cli pcb export drill -o ../plots/ OBC6B.kicad_pcb
kicad-cli pcb export svg --mode-single --fit-page-to-board --exclude-drawing-sheet -l F.Silkscreen,F.Cu,Edge.Cuts -o ../Board.svg OBC6B.kicad_pcb
