**Heat maps** let users understand how the activity was spread over time.
This is a great indicator of the overall community activity.

<img width="620" height="185" alt="image" src="https://github.com/user-attachments/assets/5f8886cd-4a87-47dc-bb11-56ba11d5d1da" />

The map is displayed as a grid, where each cell represents a single day.
The color (heat) of that cell indicates how many trees were updated during that day.

When calculating the heat, we count the number of trees that were added or updated during that day.
We then use the logarithmic scale to normalize the data.
You can look in the [source code][1] for more details.

[1]: https://github.com/umonkey/treemap/blob/master/frontend/src/lib/components/HeatMap/hooks.ts