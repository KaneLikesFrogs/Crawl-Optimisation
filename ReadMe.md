# Challenge #11: Taco crawl optimization

Link to challenge: https://stackoverflow.com/beta/challenges/79866337/challenge-15-mystery-alphabet-decoder 

The content of this program is responsible for solving the challenge linked above. The rest of this markdown file describes the challenge at the link (in case the link becomes "dead")

## The Challenge

Given a list of taco spots, determine the most optimal path for the taco crawl.

Important details:

- There are 10 taco spots, each with a location on a two dimensional space, i.e. (x, y) coordinates.
- You can only visit up to 8 of them (hunger isn't infinite).
- Each spot has a "tastiness" score - some of the locations have better tacos than others.
- The optimal path would return the highest total tastiness per distance traveled.
    - Sum up the tastiness of the visited taco spots (up to 8 spots)
    - Sum up the travel distance. Travel distance is the straight-line distance, calculated by the Euclidean distance formula. For example, to travel from (0,0) to (3,3) the distance is sqrt(32+32)=4.24
    - Divide by the total tastiness by distance traveled to reach those spots. This is the metric we want to optimize for.
- You start at (0,0) and finish at the last spot. No need to return back to the start.
- You can only visit each taco spot once

|Taco Spot|Coordinates|Tastiness|
|---------|-----------|---------|
|1|(2,8)|7|
|2|(15,3)|17|
|3|(6,6)|8|
|4|(20,15)|30|
|5|(11,2)|12|
|6|(14,1)|15|
|7|(7,3)|5|
|8|(1,12)|12|
|9|(3,6)|3|
|10|(14,13)|18|

At the scale of this challenge, a brute force approach could probably work. That's valid. Other approaches are welcome also.


