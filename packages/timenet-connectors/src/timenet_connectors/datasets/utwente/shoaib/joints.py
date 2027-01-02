"""The places where the files of the Shoaib dataset join separate recordings of the same activity.

The files do not mark these joints. ``find_joints.py`` finds them and writes this table.
"""

JOINT_LINES: dict[int, tuple[int, ...]] = {
    1: (15823, 42703, 43213, 47803, 50653, 53653, 55362, 55802, 58052, 60452, 62752),
    2: (37303, 48003, 51003, 56453, 58953, 61403, 61653, 61953, 62903),
    3: (37002, 39903, 43002, 48003, 51003, 57003, 59574, 62224),
    4: (39602, 48003, 51003, 57003, 59803, 62553),
    5: (47603, 50403, 53103, 53553, 56453, 58903, 61203, 61352, 61840, 62249),
    6: (17203, 48003, 51003, 56903, 60103),
    7: (48003, 51003, 57003, 60003),
    8: (3903, 7903, 48003, 51003, 56953, 60003),
    9: (11873, 13053, 13253, 14053, 16943, 29703, 48003, 51003, 56703, 59353, 61953),
    10: (48003, 51103, 57003, 60003),
}
"""For each participant, the lines of the CSV file at which another recording of the same activity starts."""
