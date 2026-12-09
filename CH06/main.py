"""
Lab: Six Degrees -- Graph Modeling & Breadth-First Search
Chapter 6 concepts: representing a network as a graph (dict of lists),
and using a queue-based BFS to answer "is there a path?" and
"what's the shortest path?", plus a topological sort mini-exercise.
"""

import collections


# ---------------------------------------------------------------------------
# PART 1 DATA: a small professional/social network
# NOTE: this graph deliberately contains a CYCLE (peggy -> you) so that
# search() MUST use a `searched` set or it will hang forever.
# ---------------------------------------------------------------------------
network = {
    "you": ["alice", "bob", "claire"],
    "alice": ["peggy"],
    "bob": ["anuj", "peggy"],
    "claire": ["thom", "jonny"],
    "peggy": ["you", "maria"],   # cycle back to "you"!
    "anuj": [],
    "thom": ["diego"],
    "jonny": ["sam"],
    "maria": ["lee"],
    "diego": [],
    "sam": [],
    "lee": [],
}

# Which skill(s) each person has. Used by person_has_skill().
skills = {
    "you": ["project_management"],
    "alice": ["design"],
    "bob": ["sales"],
    "claire": ["marketing"],
    "peggy": ["finance"],
    "anuj": ["manufacturing"],
    "thom": ["design"],
    "jonny": ["sales"],
    "maria": ["manufacturing"],
    "diego": ["python"],
    "sam": ["python"],
    "lee": ["manufacturing"],
}


def person_has_skill(name, skill_to_find):
    """Return True if `name` has `skill_to_find`, else False (no KeyError)."""
    persons_skills = skills.get(name, [])
    return skill_to_find in persons_skills


def search(start_name, skill_to_find):
    """BFS: True if anyone reachable from start_name has skill_to_find."""
    search_queue = collections.deque()
    search_queue.extend(network[start_name])
    searched = set()

    while search_queue:
        person = search_queue.popleft()
        if person not in searched:
            if person_has_skill(person, skill_to_find):
                return True
            search_queue.extend(network[person])
            searched.add(person)
    return False


# ---------------------------------------------------------------------------
# PART 2: shortest path (degree of separation), not just True/False
# ---------------------------------------------------------------------------
def search_shortest_path(start_name, skill_to_find):
    """Return hop count to the nearest person with the skill, or -1."""
    search_queue = collections.deque(
        (neighbor, 1) for neighbor in network[start_name]
    )
    searched = set()

    while search_queue:
        person, distance = search_queue.popleft()
        if person not in searched:
            if person_has_skill(person, skill_to_find):
                return distance
            for neighbor in network[person]:
                search_queue.append((neighbor, distance + 1))
            searched.add(person)
    return -1


def search_with_path(start_name, skill_to_find):
    """Return the shortest path (list of names) to someone with the skill, or []."""
    search_queue = collections.deque(network[start_name])
    searched = set()
    came_from = {neighbor: start_name for neighbor in network[start_name]}

    while search_queue:
        person = search_queue.popleft()
        if person not in searched:
            if person_has_skill(person, skill_to_find):
                path = [person]
                while path[-1] != start_name:
                    path.append(came_from[path[-1]])
                path.reverse()
                return path
            for neighbor in network[person]:
                if neighbor not in came_from:
                    came_from[neighbor] = person
                    search_queue.append(neighbor)
            searched.add(person)
    return []


# ---------------------------------------------------------------------------
# PART 3: topological sort mini-exercise
# dependency_graph[step] = [steps that must happen BEFORE `step`]
# ---------------------------------------------------------------------------
dependency_graph = {
    "create_repo_template": [],
    "write_starter_code": ["create_repo_template"],
    "write_tests": ["write_starter_code"],
    "create_classroom_assignment": ["write_starter_code", "write_tests"],
    "invite_students": ["create_classroom_assignment"],
    "grade_submissions": ["invite_students"],
}

proposed_order = [
    "create_repo_template",
    "write_starter_code",
    "write_tests",
    "create_classroom_assignment",
    "invite_students",
    "grade_submissions",
]


def is_valid_order(order, dep_graph):
    """True if every step appears only after all of its dependencies."""
    position = {step: i for i, step in enumerate(order)}
    for step, deps in dep_graph.items():
        if step not in position:
            return False
        for dep in deps:
            if dep not in position or position[dep] >= position[step]:
                return False
    return True


def topological_sort(dep_graph):
    """Return a valid topological ordering of dep_graph."""
    order = []
    while len(order) < len(dep_graph):
        progressed = False
        for step, deps in dep_graph.items():
            if step not in order and all(d in order for d in deps):
                order.append(step)
                progressed = True
        if not progressed:  # cycle guard: avoid looping forever
            raise ValueError("dependency graph has a cycle")
    return order


if __name__ == "__main__":
    print(search("you", "manufacturing"))
    print(search("you", "python"))
    print(search_shortest_path("you", "manufacturing"))
    print(search_with_path("you", "python"))
    print(is_valid_order(proposed_order, dependency_graph))
    print(topological_sort(dependency_graph))
