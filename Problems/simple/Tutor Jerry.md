# Tutor Jerry
**Algorithm:** MultiSort
Everyone in Mr. Li's CS class is struggling on their assignment except Jerry. To get more people to buy Mr. Ing's chocolate, Jerry made a deal with his classmates: He will tutor everyone, and for every student who passed the assignment after his tutor, they must buy Mr. Ing's chocolate.
Each student has different amount of problems in their assignment that need Jerry's help, given by $P_i$. It is only fair that Jerry help everyone equally, so he won't be helping a student another time until everyone else is also helped once.
After all problems are fixed in a student's assignment ($P_i = 0$), the student can submit the assignment and receive a grade $G_i$ between $0$ and $100$. If the grade is equal to or more then $50$, the student is consider passed and is now responsible of buying Mr. Ing's chocolate.
Jerry needs a limited amount of people to buy Mr. Ing's chocolate, given by $K$. Once he had enough people he won't be tutoring anymore. Please find the number of students Jerry had helped submit their assignment when he stops tutoring.

## Input Specification
The first line will contain the integer $N (1 \le N \le 10^5)$, the total number of student in Mr. Li's class; $K (1 \le K \le N)$, the target amount of people to pass the assignment.
The next $N$ lines will each contain 2 space separated integer: $G_i (0 \le G_i \le 100)$, the grade of student $i$; $P_i (1 \le P_i \le 10^9)$, the problems of student $i$'s assignment.

## Output Specification
Output an integer: the number of students Jerry had helped submit their assignment immediately when $K$ of them passed.