# Juno

Juno is a research project at [[projects/agent-school|Agent School]] that investigates how a browser agent can learn to repeat a task on a website. [^remember] <!-- intro -->
Its unit of reuse is an operation such as creating a contact, which can remain meaningful even if the form moves to another page. [^remember] <!-- operation -->

## Repeating an operation

For a new contact, an agent must find the form, identify its fields, enter the values and establish that the record exists. [^remember] <!-- steps -->
Juno’s approach to [[concepts/agent-memory|agent memory]] stores a description of the operation so a subsequent attempt can start from what the agent has already learned. [^remember] <!-- memory -->
In a test reported by [[people/jack-luo|Luo]], the agent created a contact and a follow-up task, then repeated the workflow without making another write. [^remember] <!-- test -->

## Limits of the demonstration

Juno keeps [[concepts/agent-permissions|execution permissions]] under the control of the host application. [^remember] <!-- host -->
Luo’s account distinguishes the hosted research desk from a newer runtime tested largely in controlled applications. [^remember] <!-- limits -->
The report leaves open how well the system can discover operations on unfamiliar sites and detect when a previously usable procedure has gone stale. [^remember] <!-- open -->
