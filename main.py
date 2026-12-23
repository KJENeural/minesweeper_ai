import random

def create_board(rows, columns):
	return [[0 for _ in range(columns)] for _ in range(rows)]


def print_board(board):
	for row in board:
		for cell in row:
			print(cell, end=" ")
		print()


def place_mines(board, mine_count):
	rows = len(board)
	columns = len(board[0]) if rows else 0
	available_cells = rows * columns

	if mine_count < 0:
		raise ValueError("mine_count cannot be negative")
	if mine_count > available_cells:
		raise ValueError("mine_count cannot exceed the number of board cells")

	placed = 0
	while placed < mine_count:
		row = random.randint(0, rows - 1)
		column = random.randint(0, columns - 1)
		if board[row][column] != -1:
			board[row][column] = -1
			placed += 1

	return board

def get_neighbors(board, row, column):
	neighbors = []
	rows = len(board)
	columns = len(board[0]) if rows else 0

	for row_offset in range(-1, 2):
		for column_offset in range(-1, 2):
			if row_offset == 0 and column_offset == 0:
				continue

			neighbor_row = row + row_offset
			neighbor_column = column + column_offset

			if 0 <= neighbor_row < rows and 0 <= neighbor_column < columns:
				neighbors.append((neighbor_row, neighbor_column))

	return neighbors


def count_neighboring_mines(board, row, column):
	mine_count = 0
	for neighbor_row, neighbor_column in get_neighbors(board, row, column):
		if board[neighbor_row][neighbor_column] == -1:
			mine_count += 1
	return mine_count


# Test get_neighbors()
board = create_board(10, 10)

# Test 1: Middle cell (should have 8 neighbors)
assert len(get_neighbors(board, 4, 4)) == 8

# Test 2: Top-left corner (should have 3 neighbors)
assert len(get_neighbors(board, 0, 0)) == 3

# Test 3: Bottom-right corner (should have 3 neighbors)
assert len(get_neighbors(board, 9, 9)) == 3

# Test 4: Top edge (should have 5 neighbors)
assert len(get_neighbors(board, 0, 5)) == 5

# Test 5: Verify exact neighbor coordinates
assert set(get_neighbors(board, 0, 0)) == {
    (0, 1), (1, 0), (1, 1)
}

print("All neighbor tests passed!")



