Every semester I meet students who can say "RAG", "LoRA" and "LangGraph" in one breath. Ask what problem any of them solved, and the room goes quiet. Ask how a vector database stores a sentence, and someone answers "as a vector" and stops there. In interviews the same students are asked to name the types of chunking, to explain LCEL, or to say why a closed model cannot be fine-tuned on their own machine, and they guess.

This is not their fault. Most material teaches each idea as a finished object: here is the transformer, here is its diagram, here is the code. The idea arrives without its reason. A student who learns ideas this way can repeat them but cannot reason with them, and cannot tell when one is the wrong tool.

This book teaches every idea the way it actually arrived: as the fix for something that broke. Hand-written rules could not keep up with real data, so machines learned rules from examples. Hand-made features failed on images and text, so networks learned their own features. Recurrent networks forgot long sentences, so attention let every word look at every other word. Language models knew only their training data, so retrieval brought in fresh documents. Agents were rebuilt for every new task, so expertise was packaged into reusable skills. Each chapter opens with what broke, shows what fixed it, and ends with what broke next. Read in order, the chapters tell one story, from pattern classification in the 1930s to the agents of today.

Three decisions shape every page.

First, **pictures before symbols**. Each concept starts with a picture that uses real numbers, then plain words, then a worked example by hand, and only then the formula, in the same colours as the picture. Formulas still matter, because papers and interviewers use them, but a formula should name something you already understand.

Second, **everything runs**. Every code listing in this book comes from a notebook in the public repository. Each notebook is executed from top to bottom before it is published, and an automatic check runs all of them again on Windows and Linux after every change. If a number is printed in the book, a computer produced it.

Third, **interview-ready, not interview-only**. Every chapter ends with the questions interviewers actually ask about its topic, including the follow-up questions about shapes, sizes and trade-offs, with model answers. They come last, after the understanding they depend on.

The book is free. The text and diagrams may be shared and adapted for teaching, and the code may be reused anywhere. My aim is simple: that a student anywhere, with a laptop and an internet connection, can go from zero to building, deploying and explaining modern AI systems, and can trust every page while doing it.

This is a draft. If something is unclear, wrong or out of date, I want to know.

**Rohit Bharti**  
December 2026
