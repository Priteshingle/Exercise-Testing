# Bug Report

## Bug
Student average marks were calculated incorrectly.

## Steps to Reproduce

1. Call calculate_average()
2. Pass marks [80, 90, 70]
3. Check the returned average

## Expected Result

80

## Actual Result

60

## Cause

The code divided the total marks by len(marks) + 1
instead of len(marks).

## Fix

Changed:

sum(marks) / (len(marks) + 1)

to:

sum(marks) / len(marks)

## Test Added

test_average_marks()

## Status

Fixed