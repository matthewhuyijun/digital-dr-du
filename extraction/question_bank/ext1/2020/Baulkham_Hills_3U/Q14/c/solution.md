#### (i)
There are $n$ different titles, with $p$ identical copies of each title.
The total number of books is $n \times p$.

Since the $p$ copies of each of the $n$ titles are identical, we are arranging $np$ objects where there are $n$ distinct groups of $p$ identical objects.
Using the multinomial coefficient for permutations of repeated items:

$$\text{Number of arrangements} = \frac{(np)!}{(p!)^n}$$

#### (ii)
We want to borrow at least one book, but we cannot borrow multiple copies of the same title.

For each of the $n$ different titles, we can either:
1. Borrow exactly **one** copy of this title. Since there are $p$ copies available, and each copy has a unique barcode, there are $p$ ways to select which specific copy to borrow.
2. Borrow **none** of this title. There is $1$ way to do this (simply not borrowing it).

Thus, for each title, there are $p + 1$ possible choices.
Since there are $n$ independent titles, the total number of selection choices is:

$$(p + 1)^n$$

However, this total includes the single scenario where we choose **none** of all the titles (borrowing 0 books in total).
Since we are required to borrow **at least one** book, we must subtract this $1$ invalid option.

Therefore, the number of ways is:

$$(p + 1)^n - 1$$