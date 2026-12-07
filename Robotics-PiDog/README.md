# Marmaduke PiDog Dance Show

## Project Overview
For my robotics project, I programmed a SunFounder PiDog robot named Marmaduke to perform a dance routine using Python. The program combines different movements, sound effects, and background music.

## What I Worked On
I created a sequence of movements including standing, sitting, stretching, lying down, shaking the head, and wagging the tail. I used loops, functions, and the SunFounder PiDog preset actions to organize the dance. I also added sound effects and music.

## Challenges
One of Marmaduke's rear leg servos was not working correctly and became hot. This limited the movements I could safely test. I adjusted the routine to work around the hardware problems.

## What I Learned
I learned how to organize robot movements using Python, combine different functions into one program, and troubleshoot problems involving both software and hardware.

## Future Improvements
I would like to add walking, turning, and better synchronization between the movements and music.

## Source Code
See `marmaduke_show2.py` for the Python program. The code requires SunFounder PiDog hardware and its Python library.
## How to Run

This project requires a SunFounder PiDog robot, a Raspberry Pi with the PiDog Python library installed, and FFmpeg (including ffplay).

1. Connect and power on the PiDog.
2. Set up the SunFounder PiDog software following the manufacturer's instructions.
3. Place a legally obtained MP3 file at `/home/user08/marmaduke_music.mp3`, or update the path in the Python code.
4. Open a terminal in the folder containing `marmaduke_show2.py`.
5. Run:

```bash
python3 marmaduke_show2.py
```
## Project Demonstration

Watch Marmaduke performing the programmed movements in my robotics project.

[Watch Marmaduke's Demonstration](https://youtube.com/shorts/d8QRz1fqhlE)

**Note:** The dance routine uses preset PiDog actions. Actual movements depend on the robot's hardware condition. Do not run the routine with a damaged or overheating servo.
