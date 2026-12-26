class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0
        visited = set()
        DIRS = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        rows, cols = len(grid), len(grid[0])

        def can_visit(row: int, col: int) -> bool:
            if row < 0 or col < 0 or row == rows or col == cols or (row,col) in visited or grid[row][col] == "0":
                return False
            return True

        def visit(row: int, col: int) -> None:
            if not can_visit(row, col):
                return
            visited.add((row, col))
            
            for dr, dc in DIRS:
                visit(row + dr, col + dc)
        
        for row in range(rows):
            for col in range(cols):
                if grid[row][col] == "1" and (row, col) not in visited:
                    visit(row, col)
                    count += 1
        
        return count

            
        