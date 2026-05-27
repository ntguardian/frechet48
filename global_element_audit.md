# Global random-element bracket-notation audit

Fréchet writes the **global random element** (a random element viewed as a function across all trials, living in $\frfont{B}_k$/$\Delta$) as `[X]`, distinct from `X` (its value in one trial). This audit lists candidate instances so the notation can be migrated to a `\glob{X}` macro.

**Mark the `Change?` column** (first column): `X` = convert to `\glob{}`; `-` = complex/special case; blank = leave as-is. Columns are whitespace-padded so they stay aligned in a plain-text editor.

**Candidate filter.** Included: element-like brackets `[X] [Y] [Z] [T] [X_n] [\hat{X}_n] [X(t)] [a] [a_n] [\alpha] [\E{X(t)}] [\typpos{X(t)}]` and uppercase-element differences. Excluded (not global elements): root indices `[k] [2r] [h]`, optional args `[I] [1\degsym]`, page refs `[p.~..]`, power-grouping `[..]^k`, distance products `[\dist{}{}]`, lowercase-function grouping `[x(t)-b(t)]`.

**Pairing.** EN and FR lines are paired positionally within each `\frchunk`/`\enchunk` pair (0 count mismatches, so the line numbers align).

**Total:** 61 candidate lines.

| Change? | English notation                    | File                               | EN line | FR line |
|---------|-------------------------------------|------------------------------------|---------|---------|
|         | `[X] [Y]`                           | RandomFunctions-content.tex        | 159     | 128     |
|         | `[X(t_0)] [X]`                      | RandomFunctions-content.tex        | 161     | 130     |
|         | `[X(t)] [X(t_0)]`                   | RandomFunctions-content.tex        | 169     | 138     |
|         | `[X(t)]`                            | RandomFunctions-content.tex        | 376     | 336     |
|         | `[X] [Y]`                           | RandomFunctions-content.tex        | 377     | 337     |
|         | `[X(t)] [X(t')]`                    | RandomFunctions-content.tex        | 379     | 339     |
|         | `[X(t_n)] [X(t'_n)]`                | RandomFunctions-content.tex        | 387     | 347     |
|         | `[X(t_{n_r})] [X(t'_{n_r})]`        | RandomFunctions-content.tex        | 392     | 352     |
|         | `[X(t_{n_r})] [X(u)] [X(t'_{n_r})]` | RandomFunctions-content.tex        | 393     | 353     |
|         | `[X(t)] [X(t')]`                    | RandomFunctions-content.tex        | 399     | 359     |
|         | `[X^{(n)}] [X_0^{(n)}]`             | RandomFunctions-content.tex        | 465     | 421     |
|         | `[X^{(n)}] [X] [X_0^{(n)}] [X_0]`   | RandomFunctions-content.tex        | 470     | 426     |
|         | `[Y_n] [Y]`                         | StochasticConvergences-content.tex | 27      | 17      |
|         | `[X] [X_n]`                         | StochasticConvergences-content.tex | 79      | 32      |
|         | `[X] [a_n]`                         | StochasticConvergences-content.tex | 82      | 35      |
|         | `[X_n] [b_n]`                       | StochasticConvergences-content.tex | 85      | 38      |
|         | `[X] [b_n] [X_n]`                   | StochasticConvergences-content.tex | 90      | 43      |
|         | `[X_n] [a_n] [X]`                   | StochasticConvergences-content.tex | 94      | 47      |
|         | `[X] [X_n]`                         | StochasticConvergences-content.tex | 98      | 51      |
|         | `[X] [\hat{X}_n] [X_n]`             | StochasticConvergences-content.tex | 106     | 59      |
|         | `[X] [\hat{X}_n] [X_n]`             | StochasticConvergences-content.tex | 110     | 63      |
|         | `[X] [\hat{X}_n]`                   | StochasticConvergences-content.tex | 114     | 67      |
|         | `[X] [\alpha] [\hat{X}_n]`          | StochasticConvergences-content.tex | 120     | 73      |
|         | `[X] [\alpha]`                      | StochasticConvergences-content.tex | 122     | 75      |
|         | `[Y_n] [Y]`                         | StochasticConvergences-content.tex | 163     | 131     |
|         | `[Z] [Y]`                           | StochasticConvergences-content.tex | 168     | 136     |
|         | `[X] [Y] [Y_n]`                     | StochasticConvergences-content.tex | 328     | 271     |
|         | `[X] [Y]`                           | StochasticConvergences-content.tex | 332     | 275     |
|         | `[X] [Y]`                           | StochasticConvergences-content.tex | 339     | 282     |
|         | `[Y_n] [Y]`                         | StochasticConvergences-content.tex | 344     | 287     |
|         | `[X] [Y]`                           | StochasticConvergences-content.tex | 504     | 431     |
|         | `[X_n]`                             | StochasticConvergences-content.tex | 507     | 434     |
|         | `[X_n] [X_m]`                       | StochasticConvergences-content.tex | 510     | 437     |
|         | `[X_{N_p}] [Y]`                     | StochasticConvergences-content.tex | 549     | 476     |
|         | `[X_n] [Y] [X_{N_p}]`               | StochasticConvergences-content.tex | 553     | 480     |
|         | `[X_n] [Y]`                         | StochasticConvergences-content.tex | 555     | 482     |
|         | `[Z] [Y] [X_n]`                     | StochasticConvergences-content.tex | 564     | 491     |
|         | `[Z] [Y]`                           | StochasticConvergences-content.tex | 566     | 493     |
|         | `[X] [Y]`                           | StochasticConvergences-content.tex | 844     | 709     |
|         | `[X, X^{(n)}]`                      | StochasticConvergences-content.tex | 1926    | 1784    |
|         | `[\typpos{X(t)}] [X(t)]`            | TypicalPositions-content.tex       | 1041    | 748     |
|         | `[\typpos{X(t)}]`                   | TypicalPositions-content.tex       | 1204    | 926     |
|         | `[\typpos{X(t)}]`                   | TypicalPositions-content.tex       | 1207    | 929     |
|         | `[\E{Z(t)}]`                        | TypicalPositions-content.tex       | 1253    | 992     |
|         | `[\E{X(t)}] [\E{Z(t)}]`             | TypicalPositions-content.tex       | 1258    | 1011    |
|         | `[\E{X(t)}]`                        | TypicalPositions-content.tex       | 1262    | 1017    |
|         | `[\typpos{X(t)}]`                   | TypicalPositions-content.tex       | 1266    | 1023    |
|         | `[Y] [Z]`                           | TypicalPositions-content.tex       | 1333    | 1292    |
|         | `[Y] [Z]`                           | TypicalPositions-content.tex       | 1341    | 1300    |
|         | `[Y] [Z]`                           | TypicalPositions-content.tex       | 1342    | 1301    |
|         | `[Y] [Z]`                           | TypicalPositions-content.tex       | 1348    | 1307    |
|         | `[Y]`                               | TypicalPositions-content.tex       | 1349    | 1308    |
|         | `[Y] [Z] [T]`                       | TypicalPositions-content.tex       | 1350    | 1309    |
|         | `[Y] [Z]`                           | TypicalPositions-content.tex       | 1354    | 1313    |
|         | `[X] [Y]`                           | TypicalPositions-content.tex       | 1407    | 1382    |
|         | `[Y] [Z] [T]`                       | TypicalPositions-content.tex       | 1454    | 1419    |
|         | `[Y] [Z] [T]`                       | TypicalPositions-content.tex       | 1465    | 1430    |
|         | `[Y] [Z] [T]`                       | TypicalPositions-content.tex       | 1481    | 1445    |
|         | `[Y] [Z] [T]`                       | TypicalPositions-content.tex       | 1496    | 1489    |
|         | `[Y] [a]`                           | TypicalPositions-content.tex       | 1742    | 1737    |
|         | `[Y] [a]`                           | TypicalPositions-content.tex       | 1743    | 1739    |
