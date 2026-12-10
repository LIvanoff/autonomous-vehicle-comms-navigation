"""Готовое преобразование координат и задание на вызов NDT."""

import numpy as np


def make_initial_pose(x, y, z, yaw_degrees):
    angle = np.deg2rad(yaw_degrees)
    cosine, sine = np.cos(angle), np.sin(angle)
    pose = np.eye(4)
    pose[:3, :3] = [[cosine, -sine, 0], [sine, cosine, 0], [0, 0, 1]]
    pose[:3, 3] = [x, y, z]
    return pose


def localize_scan(matcher, points, initial_pose):
    # TODO: вызовите matcher.align(points, initial_pose) и верните результат.
    raise NotImplementedError("Заполните localize_scan в student.py")
