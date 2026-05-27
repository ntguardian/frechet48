# Global random-element bracket-notation audit

Fréchet writes the **global random element** (a random element viewed as a function across all trials, living in $\frfont{B}_k$/$\Delta$) as `[X]`, distinct from `X` (its value in one trial). This audit lists candidate instances so the notation can be migrated to a `\glob{X}` macro.

**Mark the `Change?` column** (first column): `X` = convert to `\glob{}`; `-` = complex/special case; blank = leave as-is. Columns are whitespace-padded so they stay aligned in a plain-text editor.

**Candidate filter.** Included: element-like brackets `[X] [Y] [Z] [T] [X_n] [\hat{X}_n] [X(t)] [a] [a_n] [\alpha] [\E{X(t)}] [\typpos{X(t)}]` and uppercase-element differences. Excluded (not global elements): root indices `[k] [2r] [h]`, optional args `[I] [1\degsym]`, page refs `[p.~..]`, power-grouping `[..]^k`, distance products `[\dist{}{}]`, lowercase-function grouping `[x(t)-b(t)]`.

**Pairing.** EN and FR lines are paired positionally within each `\frchunk`/`\enchunk` pair (0 count mismatches, so the line numbers align).

**Total:** 61 candidate lines.

| Change? | English notation                    | File                               | EN line | FR line |
|---------|-------------------------------------|------------------------------------|---------|---------|
| X       | `[X] [Y]`                           | RandomFunctions-content.tex        | 159     | 128     |
| X       | `[X(t_0)] [X]`                      | RandomFunctions-content.tex        | 161     | 130     |
| X       | `[X(t)] [X(t_0)]`                   | RandomFunctions-content.tex        | 169     | 138     |
| X       | `[X(t)]`                            | RandomFunctions-content.tex        | 376     | 336     |
| X       | `[X] [Y]`                           | RandomFunctions-content.tex        | 377     | 337     |
| X       | `[X(t)] [X(t')]`                    | RandomFunctions-content.tex        | 379     | 339     |
| X       | `[X(t_n)] [X(t'_n)]`                | RandomFunctions-content.tex        | 387     | 347     |
| X       | `[X(t_{n_r})] [X(t'_{n_r})]`        | RandomFunctions-content.tex        | 392     | 352     |
| X       | `[X(t_{n_r})] [X(u)] [X(t'_{n_r})]` | RandomFunctions-content.tex        | 393     | 353     |
| X       | `[X(t)] [X(t')]`                    | RandomFunctions-content.tex        | 399     | 359     |
| X       | `[X^{(n)}] [X_0^{(n)}]`             | RandomFunctions-content.tex        | 465     | 421     |
| X       | `[X^{(n)}] [X] [X_0^{(n)}] [X_0]`   | RandomFunctions-content.tex        | 470     | 426     |
| X       | `[Y_n] [Y]`                         | StochasticConvergences-content.tex | 27      | 17      |
| X       | `[X] [X_n]`                         | StochasticConvergences-content.tex | 79      | 32      |
| X       | `[X] [a_n]`                         | StochasticConvergences-content.tex | 82      | 35      |
| X       | `[X_n] [b_n]`                       | StochasticConvergences-content.tex | 85      | 38      |
| X       | `[X] [b_n] [X_n]`                   | StochasticConvergences-content.tex | 90      | 43      |
| X       | `[X_n] [a_n] [X]`                   | StochasticConvergences-content.tex | 94      | 47      |
| X       | `[X] [X_n]`                         | StochasticConvergences-content.tex | 98      | 51      |
| X       | `[X] [\hat{X}_n] [X_n]`             | StochasticConvergences-content.tex | 106     | 59      |
| X       | `[X] [\hat{X}_n] [X_n]`             | StochasticConvergences-content.tex | 110     | 63      |
| X       | `[X] [\hat{X}_n]`                   | StochasticConvergences-content.tex | 114     | 67      |
| X       | `[X] [\alpha] [\hat{X}_n]`          | StochasticConvergences-content.tex | 120     | 73      |
| X       | `[X] [\alpha]`                      | StochasticConvergences-content.tex | 122     | 75      |
| X       | `[Y_n] [Y]`                         | StochasticConvergences-content.tex | 163     | 131     |
| X       | `[Z] [Y]`                           | StochasticConvergences-content.tex | 168     | 136     |
| X       | `[X] [Y] [Y_n]`                     | StochasticConvergences-content.tex | 328     | 271     |
| X       | `[X] [Y]`                           | StochasticConvergences-content.tex | 332     | 275     |
| X       | `[X] [Y]`                           | StochasticConvergences-content.tex | 339     | 282     |
| X       | `[Y_n] [Y]`                         | StochasticConvergences-content.tex | 344     | 287     |
| X       | `[X] [Y]`                           | StochasticConvergences-content.tex | 504     | 431     |
| X       | `[X_n]`                             | StochasticConvergences-content.tex | 507     | 434     |
| X       | `[X_n] [X_m]`                       | StochasticConvergences-content.tex | 510     | 437     |
| X       | `[X_{N_p}] [Y]`                     | StochasticConvergences-content.tex | 549     | 476     |
| X       | `[X_n] [Y] [X_{N_p}]`               | StochasticConvergences-content.tex | 553     | 480     |
| X       | `[X_n] [Y]`                         | StochasticConvergences-content.tex | 555     | 482     |
| X       | `[Z] [Y] [X_n]`                     | StochasticConvergences-content.tex | 564     | 491     |
| X       | `[Z] [Y]`                           | StochasticConvergences-content.tex | 566     | 493     |
| X       | `[X] [Y]`                           | StochasticConvergences-content.tex | 844     | 709     |
| X       | `[X, X^{(n)}]`                      | StochasticConvergences-content.tex | 1926    | 1784    |
| X       | `[\typpos{X(t)}] [X(t)]`            | TypicalPositions-content.tex       | 1041    | 748     |
| X       | `[\typpos{X(t)}]`                   | TypicalPositions-content.tex       | 1204    | 926     |
| X       | `[\typpos{X(t)}]`                   | TypicalPositions-content.tex       | 1207    | 929     |
| X       | `[\E{Z(t)}]`                        | TypicalPositions-content.tex       | 1253    | 992     |
| X       | `[\E{X(t)}] [\E{Z(t)}]`             | TypicalPositions-content.tex       | 1258    | 1011    |
| X       | `[\E{X(t)}]`                        | TypicalPositions-content.tex       | 1262    | 1017    |
| X       | `[\typpos{X(t)}]`                   | TypicalPositions-content.tex       | 1266    | 1023    |
| X       | `[Y] [Z]`                           | TypicalPositions-content.tex       | 1333    | 1292    |
| X       | `[Y] [Z]`                           | TypicalPositions-content.tex       | 1341    | 1300    |
| X       | `[Y] [Z]`                           | TypicalPositions-content.tex       | 1342    | 1301    |
| X       | `[Y] [Z]`                           | TypicalPositions-content.tex       | 1348    | 1307    |
| X       | `[Y]`                               | TypicalPositions-content.tex       | 1349    | 1308    |
| X       | `[Y] [Z] [T]`                       | TypicalPositions-content.tex       | 1350    | 1309    |
| X       | `[Y] [Z]`                           | TypicalPositions-content.tex       | 1354    | 1313    |
| X       | `[X] [Y]`                           | TypicalPositions-content.tex       | 1407    | 1382    |
| X       | `[Y] [Z] [T]`                       | TypicalPositions-content.tex       | 1454    | 1419    |
| X       | `[Y] [Z] [T]`                       | TypicalPositions-content.tex       | 1465    | 1430    |
| X       | `[Y] [Z] [T]`                       | TypicalPositions-content.tex       | 1481    | 1445    |
| X       | `[Y] [Z] [T]`                       | TypicalPositions-content.tex       | 1496    | 1489    |
| X       | `[Y] [a]`                           | TypicalPositions-content.tex       | 1742    | 1737    |
| X       | `[Y] [a]`                           | TypicalPositions-content.tex       | 1743    | 1739    |
