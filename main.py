from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot

# Generate figures
draw_line_plot()
draw_bar_plot()
draw_box_plot()

# Run tests
import unittest
from test_module import TimeSeriesVisualizerTestCase

if __name__ == "__main__":
    unittest.main()
