# Data for Part VI

**`alice_in_wonderland.txt`**: Lewis Carroll, *Alice's Adventures in Wonderland* (1865), the Project Gutenberg
edition (eBook #11, Millennium Fulcrum Edition 3.0), with the Gutenberg header and licence text removed. The work is in
the public domain. Used in Chapter VI.1.


`sms_spam.tsv` is the **SMS Spam Collection v.1** by Tiago A. Almeida and José María Gómez Hidalgo (2011): 5,574 real
English text messages, mostly from Singapore and the UK, each labelled `ham` (normal) or `spam`. Tab-separated, no
header: label, then message. Licence: CC BY 4.0 (UCI Machine Learning Repository). The copy here comes from Kevin
Markham's public tutorial repository (github.com/justmarkham/pycon-2016-tutorial), which reproduces the UCI file.

The messages are real and informal (slang, abbreviations, typos), and some spam is commercial or adult-themed. About
400 messages appear more than once; the chapters remove duplicates before splitting, so that the same message is never
in both the training and the test set.

Citation: T. A. Almeida, J. M. Gómez Hidalgo and A. Yamakami, "Contributions to the study of SMS spam filtering: new
collection and results", *ACM Symposium on Document Engineering*, 2011.
