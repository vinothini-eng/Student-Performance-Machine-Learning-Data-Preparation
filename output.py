Python 3.14.5 (tags/v3.14.5:5607950, May 10 2026, 10:43:50) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.

= RESTART: C:\Users\Vinothini\Desktop\python programs triaining  period\day5\project 3\student performance.py

Dataset loaded successfully!
STUDENT PERFORMANCE DATASET
    Student_ID  Study_Hours  Sleep_Hours  Attendance  Exam_Score
0            1            2            5          60          55
1            2            3            6          72          58
2            3            1            4          50          45
3            4            4            6          80          68
4            5            5            7          85          74
5            6            3            5          70          62
6            7            6            7          90          78
7            8            2            6          65          57
8            9            7            8          92          82
9           10            4            5          75          67
10          11            5            6          88          73
11          12            6            7          91          79
12          13            3            5          68          60
13          14            1            4          55          48
14          15            7            7          93          84
15          16            2            6          63          54
16          17            4            5          77          66
17          18            6            6          89          76
18          19            5            7          87          74
19          20            3            4          62          59

Dataset Shape:
(20, 5)

Dataset Information:
<class 'pandas.DataFrame'>
RangeIndex: 20 entries, 0 to 19
Data columns (total 5 columns):
 #   Column       Non-Null Count  Dtype
---  ------       --------------  -----
 0   Student_ID   20 non-null     int64
 1   Study_Hours  20 non-null     int64
 2   Sleep_Hours  20 non-null     int64
 3   Attendance   20 non-null     int64
 4   Exam_Score   20 non-null     int64
dtypes: int64(5)
memory usage: 932.0 bytes
None

Missing Values:
Student_ID     0
Study_Hours    0
Sleep_Hours    0
Attendance     0
Exam_Score     0
dtype: int64

Duplicate Values:
0

Features (X):
    Study_Hours  Sleep_Hours  Attendance
0             2            5          60
1             3            6          72
2             1            4          50
3             4            6          80
4             5            7          85
5             3            5          70
6             6            7          90
7             2            6          65
8             7            8          92
9             4            5          75
10            5            6          88
11            6            7          91
12            3            5          68
13            1            4          55
14            7            7          93
15            2            6          63
16            4            5          77
17            6            6          89
18            5            7          87
19            3            4          62

Target (y):
0     55
1     58
2     45
3     68
4     74
5     62
6     78
7     57
8     82
9     67
10    73
11    79
12    60
13    48
14    84
15    54
16    66
17    76
18    74
19    59
Name: Exam_Score, dtype: int64

Training Data:
    Study_Hours  Sleep_Hours  Attendance
8             7            8          92
5             3            5          70
11            6            7          91
3             4            6          80
18            5            7          87
16            4            5          77
13            1            4          55
2             1            4          50
9             4            5          75
19            3            4          62
4             5            7          85
12            3            5          68
7             2            6          65
10            5            6          88
14            7            7          93
6             6            7          90

Testing Data:
    Study_Hours  Sleep_Hours  Attendance
0             2            5          60
17            6            6          89
15            2            6          63
1             3            6          72

Training Target:
8     82
5     62
11    79
3     68
18    74
16    66
13    48
2     45
9     67
19    59
4     74
12    60
7     57
10    73
14    84
6     78
Name: Exam_Score, dtype: int64

Testing Target:
0     55
17    76
15    54
1     58
Name: Exam_Score, dtype: int64

FINAL DATA SPLIT
X_train: (16, 3)
X_test: (4, 3)
y_train: (16,)
y_test: (4,)

Dataset preparation completed successfully!
