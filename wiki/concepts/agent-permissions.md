# Agent permissions

Agent permissions determine which information an assistant may disclose and which actions it may carry out for a user. [^remember][^asymmetry] <!-- intro -->
Two of [[people/jack-luo|Jack Luo]]’s projects illustrate checks at different stages of a task. [^calendai][^remember] <!-- contrast -->

## Before and after a change

[[projects/calendai|Calend.ai]] presents proposed changes to a calendar entry for inspection before submitting them. [^calendai] <!-- before -->
In [[projects/juno|Juno]], the host program determines which operations a model may use, and the runtime checks the resulting state after an action. [^remember] <!-- runtime -->
The distinction matters when a request is interrupted because a missing response alone cannot establish whether a write succeeded. [^remember] <!-- replay -->

## Sharing information

In [[projects/asymmetry|Asymmetry]], the agent holding a record checks both the requester’s access level and the scope of the question before releasing information. [^asymmetry] <!-- scope -->
A request for housing, for example, can be answered with a matching listing while unrelated details stay with their owner. [^asymmetry] <!-- example -->

[[concepts/openclaw|OpenClaw]] distinguishes instructions that explain a task from the tools that enable an assistant to perform it. [^tools][^claw] <!-- tools -->
