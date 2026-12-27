# T Run

T Run is a route planner built by [[people/jack-luo|Jack Luo]] to explore whether a traveler could visit every rapid transit station in [[history/boston|Boston]] in a single day. [^t-run] <!-- intro -->
The fastest transfer between two stations can involve leaving the rail network and running down the street. [^journey] <!-- problem -->
The [[interests/world-records|record attempt]] provided a reason to optimize coverage across the whole network rather than a single trip. [^t-run] <!-- purpose -->

## Planning a journey

The application converts the transit authority’s published GTFS schedule into tables of trips and stops. [^t-run] <!-- feed -->
A user selects stations on a map and can compare a train journey with an estimated street run between the same endpoints. [^t-run] <!-- choice -->
Station coverage includes the intermediate stops passed on a train ride, and the planner respects the direction in which a transfer can be made. [^t-run] <!-- coverage -->

## Reading a result

T Run distinguishes a scheduled departure, an estimated run and an observed time. [^t-run] <!-- times -->
The tool supports planning a record attempt, and a computed itinerary alone establishes no record. [^t-run] <!-- record -->
Plans can be exported as JSON, CSV or a map for further inspection. [^t-run] <!-- export -->
