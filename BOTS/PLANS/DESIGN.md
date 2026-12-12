# STM design log

## 2026-12-02 | First scan-head layout

The first sketch placed a horizontal tip opposite a vertical specimen. The proposed carriage moves the sample for coarse approach, while a segmented piezo disc moves the tip during imaging. Both assemblies share a rigid base. OpenSTM informed the division of motion. Dan Berard's replaceable, electrically insulated tip socket informed the exchange concept. [OpenSTM review](DESIGN/references/OpenSTM-v3.md) ? [Berard's scan head](https://dberard.com/home-built-stm/scan-head/)

## 2026-12-02 | Revised head and exchange clearances

Reviewing OpenSTM's assembly figures led us to recess the preamp behind and below the scanner in the same block. This shortens the sensitive tip-current connection and leaves the space above the carriage free for sample exchange. The revised sketch uses a top-loading cassette and the 15 ? 10 ? 4 mm sample-table envelope extracted from OpenSTM's STEP model. [Dimensioned layout](DESIGN/rough-layout.html)

For the mock-up, allow 6 mm of carriage retraction, a 16 mm wide opening and 15 mm of clear lift above the cassette. With 2 mm of tip exposed and 3 mm engaged in the socket, the proposed geometry leaves 1 mm nominal axial surplus after a 2 mm handling allowance. These are design assumptions. Check socket engagement, tweezer sweep and usable slide travel before fixing the mounting holes.
