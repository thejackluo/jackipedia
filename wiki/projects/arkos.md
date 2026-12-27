# ARKOS

ARKOS is an open-source assistant platform developed at the MIT Student Information Processing Board. [^arkos] <!-- intro -->
[[people/jack-luo|Jack Luo]] contributed to the backend, including the organization of tools and [[concepts/agent-memory|agent memory]]. [^journey][^arkos] <!-- role -->
Luo’s account of his [[history/mit-era|MIT software work]] dates this contribution to September 2024. [^journey] <!-- community -->

## Replacing a model

ARKOS separates the language model interface from the components that describe agent behavior, retain context and expose tools. [^arkos] <!-- separation -->
Changing the model backend can therefore leave the memory component in place. [^arkos] <!-- example -->
A state graph tracks the progress of a particular workflow, while a separate module manages information intended to survive beyond it. [^arkos] <!-- state -->

## Tool integration

The tool module uses the Model Context Protocol to let more than one agent work with the same tool definition. [^arkos] <!-- tool -->
Where ARKOS defines the boundary between an agent and a tool, [[projects/juno|Juno]] investigates how a sequence of browser actions might become such a tool. [^arkos][^remember] <!-- comparison -->
