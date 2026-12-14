"""Register the historical room coordinate system to the published floor plan."""

import math

import cv2
import numpy as np


PLAN = "https://syrie-medievale.com/Images-Damas/Illustrations-Damas/DMS-mad-zahiriya-ill.1.jpg"
PIXELS_PER_METRE = 30.0  # 10 m scale bar, x=648 to 948
ORIGIN = (447, 747)     # provisional alignment of cupboard face to the first side bay
MIHRAB = (323, 973)
MODEL_MIHRAB = (44.65, 24.71)

# Survey coordinates use the face of the rear arched cupboard as the datum.
# Correspondences are native photographic pixels, before any display scaling.
CAMERA_POINTS = {
    "saxon": [
        ("island corner, middle rail", [21.523, 10.68, 38.035], [184, 206], "fit"),
        ("island corner, sill", [21.523, 4.06, 38.035], [185, 446], "fit"),
        ("lower crossbar", [21.523, 7.28, 38.035], [184, 323], "check"),
    ],
    "figure21b": [
        ("cupboard upper left", [-4.81, 16.46, .05], [25.5, 69.5], "fit"),
        ("cupboard upper right", [4.81, 16.46, .05], [55.2, 70.1], "fit"),
        ("cupboard lower right", [4.81, 3.99, .05], [55.9, 103.4], "fit"),
        ("cupboard lower left", [-4.81, 3.99, .05], [25.2, 104.2], "fit"),
        ("inner arch crown", [.34, 23.18, -.55], [39.6, 52.0], "fit"),
        ("near front cornice", [6.323, 19.10, 38.035], [98.3, 26.3], "fit"),
        ("near front rail", [6.323, 10.68, 38.035], [98.2, 81.1], "fit"),
        ("near front sill", [6.323, 4.06, 38.035], [98.6, 121.1], "fit"),
        ("distant cornice", [6.323, 19.10, 16.335], [68.7, 48.9], "fit"),
        ("distant rail", [6.323, 10.68, 16.335], [68.6, 85.4], "fit"),
        ("distant sill", [6.323, 4.06, 16.335], [69.0, 108.8], "fit"),
        ("end's outer rail", [21.523, 10.68, 38.035], [169, 80], "check"),
    ],
}


def reprojection(views):
    reports = {}
    for name, points in CAMERA_POINTS.items():
        view = views[name]
        pose = view["pose"]
        width, height = view["size"]
        focal = height / (2 * math.tan(math.radians(pose["fov"] / 2)))
        angle = .55227
        basis = np.array([[math.cos(angle), 0, math.sin(angle)], [0, 1, 0],
                          [-math.sin(angle), 0, math.cos(angle)]])
        forward = np.array(pose["forward"])
        right = np.cross(forward, pose["up"])
        projected = []
        for label, point, observed, purpose in points:
            ray = basis @ point + [-12.82839, -4.15, -40.63226] - pose["position"]
            distance = np.dot(ray, forward)
            pixel = np.array([width/2 + focal*np.dot(ray, right)/distance,
                              height/2 - focal*np.dot(ray, pose["up"])/distance])
            projected.append({"feature": label, "purpose": purpose, "observed_px": observed,
                              "projected_px": pixel.round(2).tolist(),
                              "error_px": round(float(np.linalg.norm(pixel-observed)), 2)})
        reports[name] = projected
    return reports


def register(pose):
    # A single uniform scale, with no stretching of walls. In the model +x
    # faces the mihrab; +z runs along that wall towards the second window.
    x, z = MODEL_MIHRAB
    scale = ((MIHRAB[1] - ORIGIN[1]) * x + (ORIGIN[0] - MIHRAB[0]) * z) / (x*x + z*z)
    angle = .55227
    basis = np.array([[math.cos(angle), math.sin(angle)], [-math.sin(angle), math.cos(angle)]])
    def plan_point(x, z):
        return [round(ORIGIN[0] - z*scale, 1), round(ORIGIN[1] + x*scale, 1)]
    def camera_point(position):
        x, _, z = position
        return plan_point(*(basis.T @ (np.array([x, z]) - [-12.82839, -40.63226])))
    eyes = {name: camera_point(position) for name, position in pose.items()}
    return {
        "source": PLAN, "scale_bar_px": [[648, 1146], [948, 1146]],
        "north_arrow_direction_px": [-32, -65],
        "mihrab_normal_bearing_deg": round(180 + math.degrees(math.atan2(32, 65))),
        "drawing_reading_uncertainty_m": 0.1,
        "interpretation": "Finished faces vary at piers, window seats and recesses. The 0.1 m allowance covers line placement on this raster; the historical camera registration has additional uncertainty.",
        "plan_measurements_m": {
            "central_floor": [round((447-199)/30, 2), round((942-695)/30, 2)],
            "between_recess_faces": [round((478-166)/30, 2), round((973-668)/30, 2)],
            "mihrab_clear_width": round((338-309)/30, 2),
            "flanking_window_widths": [round((276-215)/30, 2), round((431-368)/30, 2)],
            "flanking_window_center_offsets": [round((323-245.5)/30, 2), round((399.5-323)/30, 2)],
            "chamber_door_clear_width": round((338-303)/30, 2),
            "opposite_window_recess_depth": round((166-122)/30, 2),
        },
        "registration_metres_per_model_unit": round(scale/PIXELS_PER_METRE, 5),
        "viewer_metres_per_unit_from_book": 0.18,
        "model_mihrab_on_plan_px": plan_point(x, z),
        "cameras_on_plan_px": eyes,
        "door_center_px": [320.5, 668],
        "mihrab_center_px": list(MIHRAB),
        "side_wall_cupboard_anchor_px": list(ORIGIN),
    }


def draw_registration(plan_path, registration, output):
    plan = cv2.imread(str(plan_path))
    if plan is None or plan.shape[:2] != (1236, 1110):
        raise ValueError("Expected the original 1110 x 1236 survey drawing")
    labels = {"door": registration["door_center_px"], "mihrab": MIHRAB, "cupboard": ORIGIN,
              **registration["cameras_on_plan_px"]}
    for label, point in labels.items():
        x, y = [int(round(v)) for v in point]
        cv2.circle(plan, (x, y), 6, (20, 65, 180), -1, cv2.LINE_AA)
        cv2.putText(plan, label, (x+8, y-6), cv2.FONT_HERSHEY_SIMPLEX, .48,
                    (140, 55, 20), 1, cv2.LINE_AA)
    cv2.imwrite(str(output), plan)
