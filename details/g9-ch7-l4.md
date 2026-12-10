# Measures of Center and Spread

A graph gives a picture of data, but a few numbers can summarize it. One number can say where the data are centered, and another can say how spread out they are. Together they make it possible to compare two groups quickly, such as the test scores of two classes. Choosing the right measure matters, because an unsuitable one can give a misleading description.

## Key ideas

There are three measures of center. The mean is the sum of the values divided by how many there are. It is the balance point of the data. The median is the middle value of the ordered data, and for an even number of values it is the average of the two middle ones. The mode is the value that occurs most often. A set can have no mode, or more than one, and the mode is the value itself, and not the number of times that it occurs.

The spread is measured in several ways. The range is the maximum minus the minimum, which is easy to find, but uses only two values. The interquartile range, IQR, is Q3 minus Q1, and it measures the spread of the middle half of the data. The mean absolute deviation, MAD, is the mean of the distances of the values from the mean, and the standard deviation is a related measure of a typical distance from the mean. A larger value of any of these means that the data are more spread out.

The effect of an outlier is important. Add the value 100 to the data 4, 6, 6, 8, 11. The mean jumps from 7 to 135 / 6 = 22.5, while the median moves only from 6 to 7. The mean and the range are sensitive to outliers, since they use every value or the extreme values. The median and the IQR are resistant, because they depend on the middle of the data. For this reason, use the median and IQR for data that are skewed or have outliers, and use the mean and standard deviation for data that are roughly symmetric.

A common rule marks a value as an outlier if it lies below Q1 - 1.5 x IQR or above Q3 + 1.5 x IQR. This gives a consistent method, instead of a judgment by eye.

Whatever the measure, the first step is to order the data, since the median and the quartiles depend on the order. For the quartiles, split the ordered list into a lower half and an upper half, and take the median of each.

<!--fx-->
## Figure
[[fig:us-box-plot~A box-and-whisker plot on a number line from 0 to 50. Minimum 5, first quartile Q1 = 15, median 26, third quartile Q3 = 35, maximum 45. The box spans Q1 to Q3 (the interquartile range, 20).]]

## Worked examples

**Example 1: Find the mean, median, mode and range of 4, 6, 6, 8, 11.**
1. The mean is (4 + 6 + 6 + 8 + 11) / 5 = 35 / 5 = 7.
2. The median is the middle of the five ordered values, which is 6, and the mode is also 6, since it appears twice.
3. The range is 11 - 4 = 7.

**Example 2: Find the median and the IQR of 3, 5, 9, 15.**
1. There are four values, so the median is the average of the middle two: (5 + 9) / 2 = 7.
2. The lower half is 3, 5, so Q1 = 4. The upper half is 9, 15, so Q3 = 12.
3. The IQR is 12 - 4 = 8.

**Example 3: Find the mean absolute deviation of 2, 4, 6, 8.**
1. The mean is (2 + 4 + 6 + 8) / 4 = 5.
2. The distances from 5 are 3, 1, 1 and 3, and their sum is 8.
3. The MAD is 8 / 4 = 2, so a typical value is 2 units from the mean.

## Common mistakes

A frequent mistake is to find the median without ordering the data first. Another is to divide by the wrong count when finding the mean, such as dividing by 4 for five values. Students also report the number of times a value occurs as the mode, when the mode is the value. Finally, using the mean for a heavily skewed data set gives a value that is not typical, as the example with the outlier 100 shows. In such cases, the median describes the data better.
