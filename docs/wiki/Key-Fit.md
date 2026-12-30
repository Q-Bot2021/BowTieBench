# Key fit

The bowtie key is 0.25 mm wider than its socket on each flank, so the total
interference is 0.5 mm. The earlier key had 0.4 mm total clearance and
was too loose when reprinted. The key length and end clearance are
unchanged.

To tune the fit for your printer:

1. Open `mechanical/lib/bench.py`.
2. Change `key_interference` in `DT = Dovetail(...)`. A lower value gives a
   looser key.
3. Run `mechanical/components/dovetail_key` to re-export the key. The
   sockets do not change, so you do not need to reprint the tiles.

The physical fit is **Not run**. Record your printer, material and result
on [issue #2](https://github.com/Q-Bot2021/BowTieBench/issues/2).

[Visual edition](https://q-bot2021.github.io/BowTieBench/wiki/bowtiebench-key-fit.html)
