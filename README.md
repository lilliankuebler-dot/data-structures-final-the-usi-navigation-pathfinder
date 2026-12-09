# data-structures-final-the-usi-navigation-pathfinder
The USI Navigation Pathfinder
Project Name: The USI Navigation Pathfinder

Purpose
	The purpose of this project is to route USI students across a 10 waypoint campus map using Dijkstra's algorithm. It handles closed connections and daily schedules. 

The Requirements Needed
	This project must run on Python 3.11 or newer. 

GitHub Repo Link
git  https://github.com/lilliankuebler-dot/data-structures-final-the-usi-navigation-pathfinder
python 3.11 or newer

How to Run
Copy and paste coding files (after downloading them and storing them into a folder) into Java with the Python extension
or in the terminal(after downloading):
python -m unittest -v TestPathfinder.py
python RunCampus.py

RunCampus.py will run the supplied tests first, then the ten reschedules, then it will ask for a USI username.
It will only print the Final Token if all the tests are complete and PASS.

Files Contained in the Repo Link
Pathfinder.py (Graph, Dijkstra, and campus_route)
CampusMap.py, RunCampus.py, and TestPathfinder.py
DESIGN.md
Complexity_Audit.md
