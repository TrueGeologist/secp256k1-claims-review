# Can a Bitcoin private key be recovered from its public key?

*A review of five claims about breaking secp256k1*

OpenAI GPT-6.3 Astra (AI),<br>
Mukhametzianov M.R.

In her paper “Complete Break of the Elliptic Curve Discrete Logarithm Problem on Secp256k1”, dated 2 July 2026, Emel Güneş Oruç reported that her program had recovered all 1,000 private keys randomly selected for testing. She recorded the result in Table 1 of the paper available on Academia.edu. [2]

If the same result could be repeated with an arbitrary public key, one of the main safeguards protecting bitcoin would be at risk. In the published example, however, the program used the correct answer before producing its own.

We examined five claims about breaking secp256k1. In three cases, the secret number played a part in preparing the example or calculating the answer. In the other two, we could not tie a time in a table to a specific trial. None of the five publications demonstrated fast recovery of a private key when an independent tester supplied only its public key.

## How the two keys are related

A private key is a secret number. When you send bitcoin, your wallet uses it to create a digital signature. Other people can check that signature using the public key. A wallet can hold many such pairs of keys. Here we consider just one pair. [14]

Bitcoin uses an elliptic curve called secp256k1. For our purposes, imagine a collection of points with a special rule for adding them together. Everyone starts with the same point. The secret number says how many copies of that point to add. The resulting point is the public key. A wallet can do the calculation quickly even when the number is enormous. [1]

Now turn the question around. Given the starting point and the coordinates of the final point, what number did the wallet use? Mathematicians call finding this number the discrete logarithm problem. There is exactly one right answer in the permitted range. How long does it take to find it?

---

## How a program got a thousand answers right

How can we tell whether a program found the right answer or already knew it? We compared the results in section 8 of the paper by Emel Güneş Oruç dated 2 July 2026 with the code printed in section 6.2. [2]

Oruç stored a public key and its corresponding secret number in each row of the test. A tester needs both. The public key goes to the program. The tester keeps the secret number to check the answer later. When did the program itself get to read that number?

Lines 370 to 385 of the text on Academia.edu show the sequence of calculations. The program first processes the public point. It then reads the original secret number from the same row. The program uses that number to compute an intermediate value, from which it calculates its answer. Finally, it compares the answer with the same secret number. The result of processing the public point plays no part in calculating the answer.

Oruç included an important comment beside this calculation. It describes a different source for the intermediate value in a production version of the program. Our finding concerns the code readers can inspect in the paper. The excerpt alone cannot tell us which version actually produced the table.

### What if the questions changed places?

Imagine two students taking different versions of an exam. Each has the answer sheet for their version. If they fill in the blanks using those sheets, the teacher could swap the question papers without changing either grade.

We can follow the same swap on paper in the example printed by Oruç. Exchange the public keys in two rows of the test but leave the stored secret numbers where they are. The first calculation in each row will now see different data. Later, each row will still supply the same secret number as before. The result of the comparison will be unchanged.

We traced this swap on paper. The conclusion assumes that every operation finishes normally and the constants shared by the trials stay fixed. The running time might change. The score would stay the same, which leaves us unable to tell how the program would perform without the answer sheet.

---

## Why the formula allows at most 257 answers

In sections 4.6, 5 and 6.1 of her paper dated 2 July 2026, Emel Güneş Oruç described a separate procedure. Its answer depends on the number of the step where a calculation stops. Everything else in the final formula stays the same across the test. [2]

Imagine a directory with ten rows, each containing one number. You could spend all day choosing a row. If you can report only the number printed there, you will never be able to give more than ten different answers. If two rows contain the same number, you have even fewer choices.

In the procedure described by Oruç, the stopping step plays the role of the row number. In section 7.11, she set a limit of 256 steps. Let us even allow the procedure to stop before the first step. The possible step numbers run from 0 to 256 inclusive. There are 257 of them. [11]

Suppose a thousand questions have a thousand **different** correct answers. At most 257 of them can appear in the directory. At least 743 questions must go unanswered or receive the wrong answer. Random generation alone does not guarantee that all the questions are different.

![Of 1,000 distinct correct answers, at most 257 can be produced by the formula.](answers-en.svg)

### How can the paper also report a thousand matches?

The code for the series of tests in section 6.2 also read the secret number from each row. That number changed from one question to the next. The limit of 257 answers applies only when the step number fully determines the result. It does not apply to a test that uses stored secrets.

The two times in the paper refer to different parts of the work. In section 6.1 Oruç estimated about 11 seconds for the whole procedure. The figure of less than a millisecond in Table 1 covered only the final formula.

---

## What was known before the calculation began?

### The distance from the middle

In his paper on symmetry in secp256k1, archived on Zenodo on 19 January 2026, Swen Werner proposed finding the position of the secret number relative to the midpoint of the range. [3]

Take a line from 0 to 100. Its midpoint is 50. If someone tells us the number we want lies 17 places to the right, we can immediately say 67. But how do we know the distance?

![Illustrative example. On a line from 0 to 100, the number 67 lies 17 units to the right of the midpoint.](midpoint-en.svg)

On page 9, Werner supplied the public point and its secret number. On page 10, he subtracted the midpoint from that number. In our example, that would mean starting with 67 and subtracting 50. This checks the distance for a known number. The example leaves open how to find the distance from the public point alone.

### Sixteen extra points

In her paper “The Sixteen-Bit Ladder”, dated 23 October 2026, Emel Güneş Oruç reported success in 20 out of 20 trials. In section 8.2, she gave a time of 240.4 milliseconds for one example, roughly a quarter of a second. The output did not include individual times for the twenty trials. [4]

By the time the clock started, the program had the public key and 16 extra points. In section 3, Oruç described how the secret number was used to prepare them. She reported a separate time of 41.35 seconds to construct common tables that could be reused across trials.

In section 5, Oruç argued that the public key uniquely determines all 16 points. Knowing that there is only one possible answer tells us little about the time it takes to find it. Even adding the 41.35 seconds would leave the cost of preparing the extra points from the public key alone unknown.

---

## Where the millisecond figures came from

### Three curves, one time

In his technical report on the N-K Universal Computer V6, dated 6 June 2026, Malik Muhammad Usman listed timings for three elliptic curves. In the table in section 8.3 on page 14, he gave the same time of 8.4 milliseconds for secp256k1, secp384r1 and secp521r1. [5]

Identical times alone do not establish an error. For example, if starting the program takes up most of the time and the figures are rounded, different calculations may appear equally fast.

To interpret the entry for Bitcoin, it would help to follow a single trial from start to finish. Which question did the program receive? What answer did it return? When did the clock start and stop? We could not match the entry to a trial with that information in the report. It also remains unclear how many attempts the 8.4 millisecond figure represents.

### What the tests of logical conditions show

On 17 August 2026, Zenodo published a paper on computational complexity by Kaoru Aguilera Katayama. Table 1 on page 5 gave an approximate time of 0.005 seconds, or 5 milliseconds, for the discrete logarithm problem on secp256k1. This could have been an estimate. We examined the accompanying file of recorded calculations. [6]

The file contained two tests of logical conditions. Imagine a row of switches. One condition might be satisfied if the first switch is on, the second is off or the third is on. The challenge is to find a position for every switch that satisfies all the conditions at once. In the problem known as 3-SAT, each condition offers three such possibilities.

The first test had 6 switches and 8 conditions. The second had 20 switches and 80 conditions. In both cases the program reported that its proposed settings passed the check. The material does not identify a public key represented by those conditions or show how a corresponding answer was checked. The two tests therefore cannot confirm a time of 5 milliseconds for the curve problem.

---

## What changes when the search is narrowed?

We selected two other publications for comparison. In both, the authors explained how the conditions of their experiments differed from those of finding an arbitrary Bitcoin private key. Those details help us interpret a perfect score in each case.

### The same curve, with known limits

In the report Breaking BTC, qBitTensor Labs described 123 timed trials on secp256k1 conducted in November 2026. All were successful. The program knew in advance which part of the range contained the answer. The sizes of those intervals ran from 76 to 88 bits. [12]

Here, one extra bit doubles the number of possibilities. Two bits give four possibilities, three bits give eight. Bitcoin private keys span nearly the entire 256-bit range. An 88-bit interval contains far less than a third of the possible numbers, even though 88 is roughly a third of 256.

Imagine sorting the entire range into boxes of equal capacity. Let each box hold as many numbers as the biggest interval tested by the laboratory. How many boxes would we need? Write down a one followed by fifty zeros. Even that many boxes would fall short. The program had already been told which box to look in. The timings describe the search inside that box.

### A similar equation with far fewer points

In his paper Breaking !Bitcoin, dated 8 December 2026, Aston Walker described a computer simulation of a quantum calculation. He tested three small curves. According to Table IV, one set contained 7 points, the next 31 and the last 79. The program succeeded in all 200 trials for each set. [13]

That adds up to 600 successful trials. They show how the simulation performed at the sizes the author could test. None used the full group of points on secp256k1. Even when two curves have equations that look identical on paper, the underlying rules of arithmetic can give them very different numbers of points.

---

## How we reviewed the claims

We selected five publications by four authors claiming a break of secp256k1. Our search through 16 December 2026 covered Academia.edu, Zenodo, the DataCite catalogue and other public sources. We examined examples, tables and saved results. For both papers by Oruç, we used the text available on Academia.edu. We did not run the authors’ programs.

In a study dated 11 December 2026, Choi Min Wook examined five quantum experiments on small curves. He reported that four already contained information about the answer in their circuit settings. [7] Sayash Kapoor and Arvind Narayanan described a similar problem in machine learning in a paper dated 14 July 2022. [10]

We also consulted the Cipher.fail review of claims about secp256k1 as it stood on 16 December 2026. [8] In an article published by PostQuantum on 26 November 2026, Marin Ivezic compared three theoretical estimates of computational complexity with costs at actual key sizes. [9]

### What evidence would change our assessment?

An independent tester selects a private key at random, giving every permitted value the same chance of selection. The program receives only the corresponding public key and the public parameters of the curve. The tester keeps the secret number private until the program commits to its answer.

The timing must include all preparation specific to that test. To judge reliability and cost, we would need a record of all attempts, including failures, as well as details about hardware, memory and work done in advance.

## Conclusion

None of the five publications demonstrated fast recovery of a Bitcoin private key from its public key alone. Our assessment concerns private keys chosen uniformly at random from the full range.

In three publications, the secret number was already used to prepare the test or calculate the answer. In the other two, we could not identify a specific trial on secp256k1 that supported the figures of 5 and 8.4 milliseconds in the tables.

For bitcoin holders, these reports give no grounds to conclude that secp256k1 has been broken. Whether someone will eventually discover an efficient way to recover the private key remains an open question.

---

## References

The bibliography gives the full original titles and links to the sources.

[1] Standards for Efficient Cryptography Group. [SEC 2. Recommended Elliptic Curve Domain Parameters](https://www.secg.org/sec2-v2.pdf#page=13). v2.0 (2010), § 2.4.1, p. 9 (PDF 13)

[2] Emel Güneş Oruç. [Complete Break of the Elliptic Curve Discrete Logarithm Problem on Secp256k1. A Pure Mathematical Solution via Bridge Equation and MSN Trace Algorithm With Complete Implementation of Batch Recovery](https://www.academia.edu/169544514/Complete_Break_of_the_Elliptic_Curve_Discrete_Logarithm_Problem_on_Secp256k1_A_Pure_Mathematical_Solution_via_Bridge_Equation_and_MSN_Trace_Algorithm_With_Complete_Implementation_of_Batch_Recovery). 2 Jul 2026 · §§ 4.6, 5, 6.1–6.2, 7.11–7.12, 8 · Academia.edu 169544514

[3] Swen Werner. [When Breaking Elliptic Curve Cryptography (ECC) is a Piece of Cake. Linearizing secp256k1 through Midpoint Symmetry](https://doi.org/10.5281/zenodo.18304863). Zenodo v6, 19 Jan 2026 · PDF pp. 9–11 · DOI 10.5281/zenodo.18304863

[4] Emel Güneş Oruç. [Blind Victory over the ECDLP. The Sixteen-Bit Ladder. A Blind and Complete Solver for the Elliptic-Curve Discrete Logarithm](https://www.academia.edu/179445760/Blind_Victory_over_the_ECDLP_The_Sixteen_Bit_Ladder_A_Blind_and_Complete_Solver_for_the_Elliptic_Curve_Discrete_Logarithm). 23 Oct 2026 · §§ 3, 5, 8.1–8.2 · Academia.edu 179445760

[5] Malik Muhammad Usman. [N-K Universal Computer V6. Complete Technical Architecture](https://doi.org/10.5281/zenodo.20566287). 6 Jun 2026 · Part VIII, § 8.3, PDF p. 14 · DOI 10.5281/zenodo.20566287

[6] Kaoru Aguilera Katayama. [Deterministic Resolution of P = NP via Discrete Non-Equilibrium Lagrangian Gauge Dynamics. Complete Cryptographic Collapse, Socio-Economic Nullification, and the Eschatological Transition](https://doi.org/10.5281/zenodo.21971858). 17 Aug 2026 · Table 1, PDF pp. 5, 9 and notebook · DOI 10.5281/zenodo.21971858

[7] Choi Min Wook. [Certifying Small Shor-ECDLP Quantum Circuits. Auditing Prior Hardware Claims, Blind Prospective Replication on IBM Heron r2, and Machine-Checked Lean 4 Verification](https://doi.org/10.5281/zenodo.25076152). Zenodo v5, 11 Dec 2026 · abstract, PDF p. 1 · DOI 10.5281/zenodo.25076152

[8] Cipher.fail. [Is secp256k1 (Bitcoin curve) broken yet?](https://cipher.fail/secp256k1/). Status page · accessed 16 Dec 2026 · cipher.fail/secp256k1/

[9] Marin Ivezic. [Zhejiang Researchers Add a Third Subexponential ECDLP Claim, but No One Has Shown an Advantage at Real Key Sizes](https://postquantum.com/security-pqc/subexponential-ecdlp-attacks/). PostQuantum, 26 Nov 2026 · postquantum.com/security-pqc/subexponential-ecdlp-attacks/

[10] Sayash Kapoor and Arvind Narayanan. [Leakage and the Reproducibility Crisis in ML-based Science](https://arxiv.org/abs/2207.07048). 2022 · arXiv 2207.07048 · general background

[11] Massachusetts Institute of Technology. [Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_textbook.pdf#page=582). 2015 · § 14.8, rule 14.8.1 · PDF p. 582

[12] qBitTensor Labs. [Breaking BTC. A Public Stress-Test of the Elliptic-Curve Cryptography Securing Bitcoin](https://www.qbittensorlabs.com/whitepapers/breaking-btc-whitepaper.pdf#page=3). Enigma / Subnet 63 · PDF pp. 3, 6–7, Table 1 · qbittensorlabs.com

[13] Aston Walker. [Breaking !Bitcoin. Shor Thaqalayn Simulation of Possibility and Impossibility of Breaking Bitcoin mBridge Encryption](https://doi.org/10.5281/zenodo.24959362). 8 Dec 2026 · Table IV, PDF pp. 2–3 · DOI 10.5281/zenodo.24959362

[14] Bitcoin Developer Guide. [Wallets](https://developer.bitcoin.org/devguide/wallets.html). Wallet programs and signing · developer.bitcoin.org
