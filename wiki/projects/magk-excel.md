# MAGK Excel

MAGK Excel is a desktop application that translates an analyst’s description of a reporting task into a reusable workflow. [^magk] <!-- intro -->
[[people/jack-luo|Luo]] describes the recurring problem as the arrival of a new financial report after an analyst has already assembled the previous quarter’s spreadsheet. [^journey] <!-- reason -->

## From a report to a workbook

A worked example combines a revenue table from an investor relations website with figures from a quarterly PDF and requests a breakdown by segment. [^magk] <!-- example -->
In the documented implementation, Amazon Bedrock interprets the request, Selenium retrieves website data and PyMuPDF extracts material from the report. [^magk] <!-- pipeline -->
The workflow then transforms the collected data and writes the result to Excel. [^magk] <!-- output -->

## Reuse

MAGK Excel preserves the steps in a report, while [[projects/juno|Juno]] studies how to preserve individual website operations. [^magk][^remember] <!-- repeat -->
A saved workflow gives an analyst a starting point when the next report appears, although a changed table layout can still require review. [^magk] <!-- check -->
