# Data for Part IX

`tiny_shakespeare.txt` is about 1.1 million characters (65 distinct) from Shakespeare's plays, concatenated by Andrej
Karpathy for his char-rnn experiments (github.com/karpathy/char-rnn) and reused in nanoGPT. Shakespeare's works are in
the public domain.

Chapters split it the usual way: the first 90% (1,003,854 characters) for training, the last 10% (111,540
characters) for testing.

**`helpdesk_train.jsonl`, `helpdesk_test.jsonl`**: 64 training and 16 test questions from parents to a made-up school,
Greenfield Public School, with the answer its helpdesk would give: 16 topics (fees, meetings, buses, leave and so on),
five wordings of each, four for training and one held out. Written for Chapter IX.4; every fact in them is invented.
