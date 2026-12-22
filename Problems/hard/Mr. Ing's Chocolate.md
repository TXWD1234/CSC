# Mr. Ing's Chocolate (DP Version)
Mr. Ing is selling cholocate bars to raise money for his daughter's gym suit, which cost $C$ dollars. Jerry wanted to help Mr. Ing out, but he hates cholocate and doesn't want to buy any, so he decided to delegate $N$ his friends to do this job. Because Jerry is INFJ, and he knows his friends well, he anticipated how much money each of them is willing to spend on his request, given by $M_i$.
But because apparently it is intimidating for him to talk to people, and different people give him different amount of horror, given by $H_i$, he wants to receive the least amount of horror while still be able to help Mr. Ing raise enough money.
Jerry's deep fried brain cannot figure that out, so he beg you to figure out the amount of people that he have to talk to, along with the total horror he is going to get. If even he talks to all his friend and still couldn't raise enough money, please tell him `"IMPOSSIBLE"`, and he will become a very sad Jerry.

## Input Specification
The first line will contain the integer $C (1 \le C \le 10^{5})$, $N (0 \le N \le 1000)$.
The next $N$ lines will contain 2 space separated integer: $H_i (0 \le H_i \le 10^9)$ and $M_i (0 \le M_i \le 10^5)$.

## Output Specification
Output 2 integers: The amount of people Jerry have to talk to to raise enough money and the amount of horror he will receive (rounded). Output `IMPOSSIBLE` when it is impossible for Jerry to raise enough money.



# Mr. Ing's Chocolate (Greedy Version)
Mr. Ing is selling cholocate bars to raise money for his daughter's gym suit, which cost $C$ dollars. Jerry wanted to help Mr. Ing out, but he hates cholocate and doesn't want to buy any, so he decided to delegate $N$ his friends to do this job. Because Jerry is INFJ, and he knows his friends well, he anticipated how much money each of them is willing to spend on his request, given by $M_i$.
But because apparently it is intimidating for him to talk to people, he wants to receive the least amount of horror while still be able to help Mr. Ing raise enough money. Different people give him different amount of horror, scaling with the amount of money he is asking, with the maximum horror when he ask the anticipated amount of money is given by &H_i&.
Jerry's deep fried brain cannot figure that out, so he beg you to figure out the amount of people that he have to talk to, along with the total horror he is going to get. If even he talks to all his friend and still couldn't raise enough money, please tell him `"IMPOSSIBLE"`, and he will become a very sad Jerry.

## Input Specification
The first line will contain the integer $C (1 \le C \le 10^{15})$, $N (0 \le N \le 10^6)$.
The next $N$ lines will contain 2 space separated integer: $H_i (0 \le H_i \le 10^9)$ and $M_i (0 \le M_i \le 10^9)$.

## Output Specification
Output 2 integers: The amount of people Jerry have to talk to to raise enough money and the amount of horror he will receive. Output `IMPOSSIBLE` when it is impossible for Jerry to raise enough money.



# Mr. Ing's Chocolate (Simple Version)
Mr. Ing is selling cholocate bars to raise money for his daughter's gym suit. Jerry wanted to help Mr. Ing out, but he hates cholocate and doesn't want to buy any, so he decided to delegate $N$ his friends to do this job. Because Jerry is INFJ, and he knows his friends well, he anticipated how much money each of them is willing to spend on his request, given by $M_i$.
But because apparently it is intimidating for him to talk to people, he can only talk to a limited amount of people, given by $L$.
Jerry's deep fried brain cannot figure that out, so he beg you to figure out the maximum amount of money that he can raise after he reached his limit.

## Input Specification
The first line will contain 2 integers: $N (0 \le N \le 10^6)$ and $L (1 \le L \le N)$.
The next $N$ lines will each contain one integer: $M_i (0 \le M_i \le 10^9)$.

## Output Specification
Output 1 integer: The amount of money he could raise at his limit.



# Mr. Ing's Chocolate (MultiSort Version)
Mr. Ing is selling cholocate bars to raise money for his daughter's gym suit. Jerry wanted to help Mr. Ing out, but he hates cholocate and doesn't want to buy any, so he decided to delegate $N$ his friends to do this job. Because Jerry is INFJ, and he knows his friends well, he anticipated how much money each of them is willing to spend on his request, given by $M_i$.
But because apparently it is intimidating for him to talk to people, he can only talk to a limited amount of people, given by $L$. Each people he talks to will also give him a certain amount of horror, given by $H_i$
Jerry's deep fried brain cannot figure that out, so he beg you to figure out the maximum amount of money that he can raise after he reached his limit.

## Input Specification
The first line will contain 2 integers: $N (0 \le N \le 10^6)$ and $L (1 \le L \le N)$.
The next $N$ lines will each contain one integer: $M_i (0 \le M_i \le 10^9)$, $H_i (0 \le H_i \le 10^9)$.

## Output Specification
Output 1 integer: The amount of money he could raise at his limit.