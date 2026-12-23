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

# ==========================================
# TEST 1: Board Creation
# ==========================================

board = create_board(10, 10)

assert len(board) == 10
assert all(len(row) == 10 for row in board)
assert all(cell == 0 for row in board for cell in row)

# Test independent rows
board[0][0] = 5
assert board[1][0] == 0

print("Board creation tests passed!")


# ==========================================
# TEST 2: Mine Placement
# ==========================================

board = create_board(10, 10)
place_mines(board, 20)

mine_total = sum(row.count(-1) for row in board)

assert mine_total == 20
assert all(cell in (0, -1) for row in board for cell in row)

# Test zero mines
empty_board = create_board(5, 5)
place_mines(empty_board, 0)

assert all(cell == 0 for row in empty_board for cell in row)

# Test invalid mine count
try:
    place_mines(create_board(3, 3), 10)
    assert False, "Expected ValueError"
except ValueError:
    pass

print("Mine placement tests passed!")


# ==========================================
# TEST 3: Neighbour Identification
# ==========================================

board = create_board(10, 10)

assert len(get_neighbors(board, 4, 4)) == 8
assert len(get_neighbors(board, 0, 0)) == 3
assert len(get_neighbors(board, 9, 9)) == 3
assert len(get_neighbors(board, 0, 5)) == 5

assert set(get_neighbors(board, 0, 0)) == {
    (0, 1), (1, 0), (1, 1)
}

assert set(get_neighbors(board, 4, 4)) == {
    (3, 3), (3, 4), (3, 5),
    (4, 3),         (4, 5),
    (5, 3), (5, 4), (5, 5)
}

print("Neighbour identification tests passed!")


# ==========================================
# TEST 4: Counting Neighbouring Mines
# ==========================================

board = create_board(5, 5)

# Manually place three mines
board[0][0] = -1
board[0][1] = -1
board[2][2] = -1

# Cell (1,1) touches all three mines
assert count_neighboring_mines(board, 1, 1) == 3

# Cell (0,2) touches two mines
assert count_neighboring_mines(board, 0, 2) == 1

# Cell (4,4) touches no mines
assert count_neighboring_mines(board, 4, 4) == 0

# Cell (3,3) touches one mine
assert count_neighboring_mines(board, 3, 3) == 1

print("Neighbouring mine count tests passed!")


# ==========================================
# TEST 5: Display Board
# ==========================================

print("\nBoard display test:")
print_board(board)


print("\nAll tests completed successfully!")
