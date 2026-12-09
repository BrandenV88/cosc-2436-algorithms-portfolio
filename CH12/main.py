"""
Lab: "You Are Your Neighbors" -- Classification, Regression, and KNN

This lab builds a hand-rolled K-Nearest-Neighbors pipeline in three parts:

  Part 1: Turn real things into numbers (features) and measure the
          straight-line distance between them.
  Part 2: Watch KNN break in two different ways -- a badly chosen k,
          and features measured on wildly different scales.
  Part 3: Reuse the exact same k_nearest() neighbors for two different
          endings -- classify() (majority vote) and predict_rating()
          (average) -- to see that classification and regression are
          one algorithm with two different endings.

Scope: no scikit-learn, no train/test split, no accuracy metrics.
Everything below is hardcoded and deterministic -- no randomness, no
file I/O -- so results can be checked exactly.
"""

import math


# ---------------------------------------------------------------------------
# PART 1: Features and distance
# ---------------------------------------------------------------------------

# The book's oranges-vs-grapefruit dataset.
# size = diameter in cm, redness = rating from 1 (very orange) to 10 (very red)
FRUITS = [
    {"size": 5, "redness": 2, "label": "orange"},
    {"size": 6, "redness": 3, "label": "orange"},
    {"size": 5, "redness": 1, "label": "orange"},
    {"size": 6, "redness": 4, "label": "orange"},
    {"size": 7, "redness": 3, "label": "orange"},
    {"size": 6, "redness": 2, "label": "orange"},
    {"size": 9, "redness": 6, "label": "grapefruit"},
    {"size": 10, "redness": 7, "label": "grapefruit"},
    {"size": 9, "redness": 8, "label": "grapefruit"},
    {"size": 11, "redness": 6, "label": "grapefruit"},
    {"size": 10, "redness": 9, "label": "grapefruit"},
    {"size": 9, "redness": 7, "label": "grapefruit"},
]

# A fruit of unknown type -- this is what we want to classify.
NEW_FRUIT = {"size": 7, "redness": 5}


def extract_features(item):
    """
    Turn a fruit dict like {"size": 5, "redness": 2, "label": "orange"}
    into a plain list of numbers: [size, redness].
    """
    size = item["size"]
    redness = item["redness"]
    return [size, redness]


def euclidean_distance(a, b):
    """
    Compute the straight-line distance between two feature lists a and b.
    """
    total = 0
    for i in range(len(a)):
        total += (a[i] - b[i]) ** 2
    return math.sqrt(total)


def k_nearest(training_set, new_item, k):
    """
    Return the k training items closest to new_item, sorted from
    nearest to farthest.
    """
    # The key function computes, for each training item, its Euclidean
    # distance to new_item["features"]. sorted() uses that distance as the
    # sort key, so the list comes back ordered nearest -> farthest (like the
    # Chapter 2 selection sort, but sorting by distance instead of by value).
    sorted_by_distance = sorted(
        training_set,
        key=lambda item: euclidean_distance(item["features"], new_item["features"]),
    )
    return sorted_by_distance[:k]


# ---------------------------------------------------------------------------
# Core KNN endings, used in Parts 1, 2, and 3
# ---------------------------------------------------------------------------

def classify(neighbors):
    """
    Majority vote: return the most common label among neighbors.
    """
    counts = {}
    for neighbor in neighbors:
        label = neighbor["label"]
        counts[label] = counts.get(label, 0) + 1

    best_label = None
    best_count = -1
    for label, count in counts.items():
        if count > best_count:
            best_count = count
            best_label = label
    return best_label


def predict_rating(neighbors):
    """
    Average: return the mean of the neighbors' "value" fields.
    """
    total = 0
    for neighbor in neighbors:
        total += neighbor["value"]
    return total / len(neighbors)


# ---------------------------------------------------------------------------
# PART 2: The two ways KNN goes wrong
# ---------------------------------------------------------------------------

# --- Failure A: the wrong k ------------------------------------------------
# 7 real "cat" points cluster near (1-3, 1-3). 7 real "dog" points cluster
# near (8-10, 8-10). One mislabeled "dog" outlier sits right next to the
# test point, inside the cat cluster.
TRAINING_SET_A = [
    {"features": [1, 1], "label": "cat"},
    {"features": [1, 2], "label": "cat"},
    {"features": [2, 1], "label": "cat"},
    {"features": [1, 3], "label": "cat"},
    {"features": [3, 1], "label": "cat"},
    {"features": [2, 3], "label": "cat"},
    {"features": [3, 2], "label": "cat"},
    {"features": [2, 2], "label": "dog"},  # mislabeled outlier, right next to the test point!
    {"features": [8, 8], "label": "dog"},
    {"features": [9, 9], "label": "dog"},
    {"features": [8, 9], "label": "dog"},
    {"features": [9, 8], "label": "dog"},
    {"features": [10, 10], "label": "dog"},
    {"features": [8, 10], "label": "dog"},
    {"features": [10, 8], "label": "dog"},
]

TEST_POINT_A = {"features": [2, 2]}

# --- Failure B: unscaled features ------------------------------------------
# feature 0 = weight in grams (hundreds), feature 1 = quality rating (1-5).
# The gram-scale feature can drown out the quality feature entirely unless
# both are rescaled to the same 0-1 range.
RAW_DATASET_B = [
    {"features": [500, 5], "label": "premium"},
    {"features": [520, 4], "label": "premium"},
    {"features": [480, 5], "label": "premium"},
    {"features": [510, 4], "label": "premium"},
    {"features": [495, 5], "label": "premium"},
    {"features": [505, 4], "label": "premium"},
    {"features": [150, 1], "label": "standard"},
    {"features": [160, 2], "label": "standard"},
    {"features": [140, 1], "label": "standard"},
    {"features": [155, 2], "label": "standard"},
    {"features": [145, 1], "label": "standard"},
    {"features": [165, 2], "label": "standard"},
]

TEST_POINT_B = {"features": [300, 5]}


def normalize(dataset):
    """
    Rescale every feature in dataset to the 0-1 range (min-max scaling).
    Returns a NEW list of dicts; every other key is copied over unchanged.
    """
    num_features = len(dataset[0]["features"])

    # Step 1: min and max of each feature column across the whole dataset.
    mins = []
    maxs = []
    for i in range(num_features):
        column = [item["features"][i] for item in dataset]
        mins.append(min(column))
        maxs.append(max(column))

    # Step 2: rescale each value with (value - min) / (max - min).
    normalized = []
    for item in dataset:
        new_features = []
        for i in range(num_features):
            span = maxs[i] - mins[i]
            if span == 0:
                # Every value identical: no variation, avoid dividing by zero.
                new_features.append(0.0)
            else:
                new_features.append((item["features"][i] - mins[i]) / span)
        new_item = dict(item)  # copy so the original is not mutated
        new_item["features"] = new_features
        normalized.append(new_item)

    return normalized


# ---------------------------------------------------------------------------
# PART 3: Same neighbors, different question -- regression
# ---------------------------------------------------------------------------

# Each user rated 3 movies everyone has seen ("features"), plus the movie
# we want to predict ("value" = star rating 1-5). "label" is just a
# derived like/dislike bucket from that same rating, so the SAME neighbor
# list can be used for both classify() and predict_rating().
USERS = [
    {"name": "Alice", "features": [5, 2, 1], "value": 5, "label": "likes"},
    {"name": "Bob", "features": [4, 3, 2], "value": 4, "label": "likes"},
    {"name": "Carol", "features": [5, 1, 1], "value": 5, "label": "likes"},
    {"name": "Dave", "features": [2, 4, 5], "value": 2, "label": "dislikes"},
    {"name": "Eve", "features": [1, 5, 4], "value": 1, "label": "dislikes"},
    {"name": "Frank", "features": [3, 3, 3], "value": 3, "label": "dislikes"},
    {"name": "Grace", "features": [5, 2, 2], "value": 4, "label": "likes"},
    {"name": "Heidi", "features": [2, 5, 5], "value": 2, "label": "dislikes"},
    {"name": "Ivan", "features": [4, 2, 1], "value": 5, "label": "likes"},
    {"name": "Judy", "features": [1, 4, 5], "value": 1, "label": "dislikes"},
]

# Sam has rated the same 3 movies but has NOT seen the target movie yet.
TARGET_USER = {"name": "Sam", "features": [5, 2, 1]}


def recommend(user, users, k):
    """
    Predict how `user` would rate the target movie, using the k users
    in `users` whose ratings on the shared movies are most similar.
    """
    neighbors = k_nearest(users, user, k)
    return predict_rating(neighbors)


# ---------------------------------------------------------------------------
# Main program -- runs all three parts with hardcoded, deterministic data
# ---------------------------------------------------------------------------

def main():
    # ----- Part 1: features and distance -----
    fruits_data = [
        {"features": extract_features(fruit), "label": fruit["label"]}
        for fruit in FRUITS
    ]
    new_fruit_item = {"features": extract_features(NEW_FRUIT)}

    fruit_neighbors = k_nearest(fruits_data, new_fruit_item, 3)
    print(fruit_neighbors)

    fruit_prediction = classify(fruit_neighbors)
    print(fruit_prediction)

    # ----- Part 2, Failure A: the wrong k -----
    for k in [1, 3, 15]:
        neighbors_a = k_nearest(TRAINING_SET_A, TEST_POINT_A, k)
        prediction_a = classify(neighbors_a)
        print(f"k={k} -> {prediction_a}")
        # k=1: only the single closest point votes, and that is the
        #      mislabeled "dog" outlier sitting right on the test point, so
        #      one bad data point decides the whole answer (too small = noise).
        # k=15: every training point votes, so "closeness" stops mattering
        #      and the answer is just the class with more points overall
        #      (8 dogs vs 7 cats), even though the test point is inside the
        #      cat cluster (too big = ignores the neighborhood).
        # k=3 is in between: the outlier is outvoted by two real cats.

    # ----- Part 2, Failure B: unscaled features -----
    raw_neighbors_b = k_nearest(RAW_DATASET_B, TEST_POINT_B, 3)
    raw_prediction_b = classify(raw_neighbors_b)
    print(raw_prediction_b)

    # Normalize the training set together with the test point so both
    # are rescaled using the same min/max.
    combined_b = RAW_DATASET_B + [{"features": TEST_POINT_B["features"], "label": None}]
    normalized_combined_b = normalize(combined_b)
    normalized_dataset_b = normalized_combined_b[:-1]
    normalized_test_point_b = {"features": normalized_combined_b[-1]["features"]}

    normalized_neighbors_b = k_nearest(normalized_dataset_b, normalized_test_point_b, 3)
    normalized_prediction_b = classify(normalized_neighbors_b)
    print(normalized_prediction_b)
    # The raw and normalized predictions differ because the weight feature
    # (in grams, values in the hundreds) was drowning out the quality rating
    # (1-5): raw distance was decided almost entirely by weight, so the test
    # point (300 g) looked closer to the light "standard" items. After
    # rescaling both features to 0-1, the quality rating (5 = top) counts as
    # much as weight, and the test point's nearest neighbors become "premium".

    # ----- Part 3: same neighbors, different question -----
    shared_neighbors = k_nearest(USERS, TARGET_USER, 3)

    # Same neighbor list, two different endings:
    predicted_label = classify(shared_neighbors)      # classification ending
    predicted_rating = predict_rating(shared_neighbors)  # regression ending
    print(predicted_label)
    print(predicted_rating)
    # The only thing that changed between the two lines above is what we DID
    # with the neighbors (majority vote vs. average), not how we found them.

    recommended_rating = recommend(TARGET_USER, USERS, 3)
    print(recommended_rating)


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------------------
# REFLECTION (answer in comments below, no code needed):
#
# 1. If you were building a KNN recommender for restaurants, what
#    features would you extract from each restaurant?
#    -> Average price, average star rating, distance from the user, cuisine
#       type (encoded as numbers), and typical wait time -- all rescaled to
#       the same 0-1 range so none dominates.
#
# 2. What would go wrong if one of those features had the exact same
#    value for every restaurant in your dataset?
#    -> That feature would add the same amount to every distance, so it
#       could never help tell one restaurant from another. It would be
#       useless (and in normalize() it would cause a divide-by-zero, since
#       max - min = 0). It is the opposite problem of Failure B: instead of
#       one feature dominating, one feature contributes nothing.
# ---------------------------------------------------------------------------
