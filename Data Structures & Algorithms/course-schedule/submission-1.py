from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = [[] for _ in range(numCourses)]
        indegrees = [0] * numCourses

        for course, pre in prerequisites:
            graph[pre].append(course)
            indegrees[course] += 1
        
        q = deque()
        for course, indegree in enumerate(indegrees):
            if indegree == 0:
                q.append(course)
        
        course_taken = 0
        while q:
            curCourse = q.popleft()
            course_taken += 1
            for course in graph[curCourse]:
                indegrees[course] -= 1
                if indegrees[course] == 0:
                    q.append(course)
        
        if course_taken == numCourses:
            return True

        return False

        # return all(indegree == 0 for indegree in indegrees)
        