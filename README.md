![Demo](demo.gif)

A plotly graph with:

- Ability to scroll and zoom
- Plots different types of channels on different subplots
- Ability to normalize all channels
- Ability to hide the legend or use it to selectively remove specific channels

# How to run

```bash
pip3 install -r requirements.txt
python quaser.py
```

# Design choices and AI use

I separated EEG, ECG, and CM into different subplots because their scales differ a lot since EEG is in the 1000 µV range, while ECG is only tens to hundreds of µV. This way, the plots don’t distort each other. I also added a normalization toggle so I can switch between preserving the raw physiological values and comparing the signal shapes on the same scale. I added a toggle for the legend because I thought the legend is unnecessary since the names of the lines are not very descriptive and take a large amount of the screen.

For AI use, I relied mainly on Co-pilot as I was not familiar with plotly and wanted to try making something with it. The design choices and the structure are not made with AI.

# Future Work

I wanted to add an animation feature to display how the data evolvs over time. However, I found that plotly is way too slow for that. I considered redoing the plots in a more effecient library but I did not have time to redo the project.



