from random import choice


class TicTacToe:
    # Комбинации выигрыша.
    WIN_COMBINATION = [{1, 2, 3}, {4, 5, 6}, {7, 8, 9},
                       {1, 4 ,7}, {2, 5, 8}, {3, 6, 9},
                       {1, 5, 9}, {3, 5, 7}]


        # Иницииализирую атрибуты экземпляра.
    def __init__(self):
        self.board = [' '] * 9
        self.available_moves = [1, 2, 3, 4, 5, 6, 7, 8, 9]
        self.current_position = 'X'
        self.player_combination = set()
        self.ai_combination = set()


        # Состояние доски.
    def print_board(self):
        print(f'{self.board[0]} | {self.board[1]} | {self.board[2]}')
        print('-' * 9)
        print(f'{self.board[3]} | {self.board[4]} | {self.board[5]}')
        print('-' * 9)
        print(f'{self.board[6]} | {self.board[7]} | {self.board[8]}')


        # Игрок делает ход.
    def user_make_move(self):
        print('Ход игрока.')
        while True:
            print(f'Доступные клетки: {self.available_moves}.')
            move = input()
            if not move.isdigit() or len(move) != 1:
                print('Некорректный ввод.')
                continue
            move = int(move)
            if move not in self.available_moves:
                print('Эта клетка уже занята.')
                continue
            break
        self.make_move_to_board(move)


        # Выбор сложности
    def select_difficulty(self):
        while True:
            difficulty = input()
            if int(difficulty) not in (1, 2, 3):
                print('Некорректный ввод.')
            else:
                break
        difficulty = int(difficulty)
        if difficulty == 1:
            return self.make_easy_move
        elif difficulty == 2:
            return self.make_middle_move
        else:
            return self.make_hard_move


        # Рандомный ход.
    def make_easy_move(self):
        print('Ход ИИ')
        move = choice(self.available_moves)
        self.make_move_to_board(move)


        # Ход с условиями.
    def make_middle_move(self):
        print('Ход ИИ!')
        # Если есть вариант - выиграть, выигрываем.
        for move in self.available_moves:
            ai_combination = self.ai_combination.copy()
            ai_combination.add(move)
            if self.check_endgame(block=ai_combination)[2] == 'o':
                return self.make_move_to_board(move)
        # Если есть вариант - блокировать, блокируем.
        for move in self.available_moves:
            player_combination = self.player_combination.copy()
            player_combination.add(move)
            if self.check_endgame(win=player_combination)[2] == 'x':
                return self.make_move_to_board(move)
        # Иначе, если центр не занят - занимаем.
        if self.board[4] == ' ':
            return self.make_move_to_board(5)
        # Иначе, если углы не заняты - занимаем.
        sides = (0, 2, 6, 8)
        for move in sides:
            if self.board[move] == ' ':
                return self.make_move_to_board(move + 1)
        # В противном случае - рандомный ход.
        move = choice(self.available_moves)
        return self.make_move_to_board(move)
        

        # Оцениваем ход, сделанный минимаксом.
    def evaluate_minimax(self, depth=0):
        for comb in self.WIN_COMBINATION:
            if comb.issubset(self.ai_combination):
                return 10 - depth # Если ИИ победил.
            if comb.issubset(self.player_combination):
                return -10 + depth # Если ИИ проиграл.
        return 0  # Продолжаем игру.


         # Логика минимакса.
    def minimax(self, depth, is_maximizing=True):
        score = self.evaluate_minimax(depth)
        if score != 0 or not self.available_moves:
            return  score

        if is_maximizing:
            best_score = -1000
            for move in self.available_moves.copy():
                self.ai_combination.add(move)
                self.available_moves.remove(move)
                score = self.minimax(depth + 1, False)
                self.ai_combination.remove(move)
                self.available_moves.append(move)
                self.available_moves.sort()
                best_score = max(best_score, score)  # Тут ИИ поймет, какой худший сценарий произойдет при определенном ходе.
            return best_score
        else:
            best_score = 1000
            for move in self.available_moves.copy():
                self.player_combination.add(move)
                self.available_moves.remove(move)
                score = self.minimax(depth + 1, True)
                self.player_combination.remove(move)
                self.available_moves.append(move)
                self.available_moves.sort()
                best_score = min(best_score, score)  # Возвращает самый худший минимум, который может произойти, если ИИ сходит определенным образом.
            return best_score


        # Минимакс.
    def make_hard_move(self):
        print('Ход ИИ!!!')
        best_score = -1000
        best_move = None
        for move in self.available_moves.copy():
            self.ai_combination.add(move)
            self.available_moves.remove(move) 
            score = self.minimax(0, False)  # Проверяем следующий ход от игрока, поэтому False
            self.ai_combination.remove(move)
            self.available_moves.append(move)
            self.available_moves.sort()
            if score > best_score:
                best_score = score
                best_move = move
        self.make_move_to_board(best_move)


         # Проверка конца игры.
    def check_endgame(self, win=None, block=None):
        player = self.player_combination
        ai = self.ai_combination
        if win:
            player = win
        if block:
            ai = block
        for comb in self.WIN_COMBINATION:
            if comb.issubset(player):
                return False, f'Победа достается {self.current_position}!', 'x'
            if comb.issubset(ai):
                return False, f'Победа достается {self.current_position}!', 'o'
        if not self.available_moves:
            return False, 'Ничья!', '_'
        return True, 'Продолжение игры', '_'


        # Отражение хода на доске, а также удаление его из возможных ходов.
    def make_move_to_board(self, move):
        self.board[move - 1] = self.current_position
        self.available_moves.remove(move)
        self.print_board()
        if self.current_position == 'X':
             self.player_combination.add(move)
        if self.current_position == 'O':
            self.ai_combination.add(move)


        # Процесс игры.
    def play(self):
        print('Добро пожаловать в крестики-нолики!')
        print('Выберите уровень сложности:')
        print('Легкий - 1\nСредний - 2\nСложный - 3\n')
        move_ai = self.select_difficulty()
        while True:
            # Ход игрока.
            self.current_position = 'X'
            self.user_make_move()
            if not self.check_endgame()[0]:
                break
            # Ход ИИ.
            self.current_position = 'O'
            move_ai()
            if not self.check_endgame()[0]:
                break
        return print(self.check_endgame()[1])

game = TicTacToe()
game.play()




 # Технически код работает безупречно, при доработке можно добавить более красочный функционал при выводе результата в терминал.