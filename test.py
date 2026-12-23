# ==========================================
# TEST 1: Board Creation
# ==========================================
from main import (
    count_neighboring_mines,
    create_board,
    get_neighbors,
    place_mines,
    print_board,
)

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

# Test negative mine count
try:
    place_mines(create_board(3, 3), -1)
    assert False, "Expected ValueError"
except ValueError:
    pass

# Test maximum valid mine count
full_board = create_board(3, 3)
place_mines(full_board, 9)

assert all(cell == -1 for row in full_board for cell in row)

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

# Test single-cell board
single_board = create_board(1, 1)

assert get_neighbors(single_board, 0, 0) == []
assert count_neighboring_mines(single_board, 0, 0) == 0

# Test rectangular board
rectangular_board = create_board(3, 5)

assert len(get_neighbors(rectangular_board, 1, 2)) == 8
assert len(get_neighbors(rectangular_board, 0, 0)) == 3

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

# Cell (0,2) touches one mine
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
