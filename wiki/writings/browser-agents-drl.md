# Browser agents and reinforcement learning

In a November 2025 essay, [[people/jack-luo|Luo]] asked why a browser assistant should need an expensive model decision for an action as small as scrolling. [^browser] <!-- intro -->
The essay outlined four proposals for distributing that work between general planning, specialized models and the user. [^browser] <!-- proposal -->

## Choosing an action

Luo proposed training narrow policies for repetitive interactions such as locating a button. [^browser] <!-- model -->
For a task with an identifiable target, the essay also considers ordinary search before asking a model to interpret an ambiguous screen. [^browser] <!-- search -->

## Learning across tasks

A short question about whether a request will recur could help distinguish a lasting preference from a one-time instruction. [^browser] <!-- preference -->
The fourth proposal was a reusable template that could describe a family of tasks while leaving the details of each run open. [^browser] <!-- template -->
The later [[projects/juno|Juno]] project explored reuse through verified operations, a different technical approach from training policies for individual clicks. [^remember][^browser] <!-- later -->
