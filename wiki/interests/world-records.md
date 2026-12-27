# Transit record planning

[[people/jack-luo|Luo]]’s proposal for a rapid transit record attempt in [[history/boston|Boston]] concerns visiting every station in a day. [^journey][^t-run] <!-- intro -->

## Which connection matters?

Counting the stations on each line is insufficient because the order of transfers affects which trains a traveler can catch. [^t-run] <!-- challenge -->
[[projects/t-run|T Run]] includes the intermediate stations on a ride in its coverage count and identifies legs that retrace part of a route. [^t-run] <!-- planning -->
A transfer can save time on the street and still leave the arrival time unchanged. If both routes catch the same train, the difference becomes time spent waiting on the platform. [^route-demo] <!-- wait -->
A minute saved becomes decisive when it puts the traveler on an earlier train. The next transfer then begins with a different set of departures available. [^journey][^route-demo] <!-- decisive -->

## Timing the attempt

The planner separates the time printed in a schedule from the time a traveler actually observes. [^t-run] <!-- evidence -->

The seven-part demonstration shows how the planner flags backtracking. Riding through a station a second time consumes part of the day without adding another station to the total. [^route-demo] <!-- backtrack -->
Luo describes the project as preparation for an attempt. The exported itinerary records a proposed sequence of rides and runs. [^route-demo] <!-- status -->
