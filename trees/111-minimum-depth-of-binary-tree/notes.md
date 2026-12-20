The tricky bit for me was the one-child case — min() would wrongly pick the empty side as depth 0, so I handled a missing left or right child separately before taking the min. Accepted 53/53, 62 ms.
