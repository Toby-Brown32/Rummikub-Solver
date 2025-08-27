from guizero import App, Text,PushButton, Box


def new_group(game_board, group_num, complete_button, created_hand_text, created_board_text, newgroup, text_board, board_title, text_hand, hand_title):
   #ask whether the user would like a new tile
    if app.yesno("new group?", "would you like a new tile group?"):
        newgroup.destroy()
        group_num = group_num + 1
        #call for the buttons to be made
        make_buttons(group_num)
        #delete the button
        #removes board and text
        if created_board_text == True and stage == 0:
            text_board.destroy()
            board_title.destroy()
            #removes board and text
        elif created_hand_text == True and stage == 1:
            text_hand.destroy()
            hand_title.destroy()
        try:
            if complete_button != 0:
               complete_button.destroy()
        except ValueError:
            complete_button = 0
    else:
        app.error("ok", "cancelling")
        #return group_num
        
def make_buttons(group_num):
    #check which stage is needed for where to store the data
    #clear groups
    button = {}
    hand = []
    group = []
    if stage == 0:
        #how it will be layed out
        buttonboard = Box(app, layout="grid")
        #makes so all numbers and colours are made
        for numbers in range(1, 14):
            for colour in range(1, 5):
                #layed out buttons in a grid that append values when they are pressed
                button[colour, numbers] = PushButton(buttonboard, command=grouping, args = [numbers, colour, group], text=numbers, grid = [numbers, colour], width=3)
                #make the buttons the correct colours and size
                if colour ==1:
                    button_colour = "green"
                elif colour ==2:
                    button_colour = "yellow"
                elif colour ==3:
                    button_colour = "blue"
                elif colour ==4:
                    button_colour = "red"
                button[colour, numbers].bg = button_colour
                button[colour, numbers].text_size = 10
                button[colour, numbers].align = "left"
        joker_button = PushButton(app, command=joker_grouping, args = [group, hand], text="Joker", width=3)
        joker_button.text_size = 10
        joker_button.align = "top"
    elif stage == 1:
        #how it will be layed out
        buttonboard = Box(app, layout="grid")
        #makes so all numbers and colours are made
        for numbers in range(1, 14):
            for colour in range(1, 5):
                #layed out buttons in a grid that append values when they are pressed
                button[colour, numbers] = PushButton(buttonboard, command=hand_grouping, args = [numbers, colour, hand], text=numbers, grid = [numbers, colour], width=3)
                #make the buttons the correct colours and size
                if colour ==1:
                    button_colour = "green"
                elif colour ==2:
                    button_colour = "yellow"
                elif colour ==3:
                    button_colour = "blue"
                elif colour ==4:
                    button_colour = "red"
                button[colour, numbers].bg = button_colour
                button[colour, numbers].text_size = 10
                button[colour, numbers].align = "left"
                #end this passage of code of button pressed
        joker_button = PushButton(app, command=joker_grouping, args = [group, hand], text="Joker", width=3)
        joker_button.text_size = 10
        joker_button.align = "top"
    finish_button = PushButton(app, command=lambda: finish_group(buttonboard, group, hand, created_board_text, created_hand_text, group_num, complete_button, finish_button, joker_button),  text="Finish group")
    finish_button.align = "bottom"
          
def joker_grouping(group, hand):
    global stage
    #append the official tile value to the board group
    tile = 999
    if stage == 0:
        group.append(tile)
    elif stage == 1:
        hand.append(tile)
    
def grouping(colour, numbers, group):
    #append the official tile value to the board group
    tile = (numbers * 100) + colour
    group.append(tile)
    print(group)
    
    
def hand_grouping(colour, numbers, hand):
    #append the official tile value to the hand group
    tile = (numbers * 100) + colour
    hand.append(tile)
    
def finish_group(buttonboard, group, hand, created_board_text, created_hand_text, group_num, complete_button, finish_button, joker_button):
    #check whether the group is valid
    #append the group to the board
    if stage == 0:
        valid = group_check(group)
        if valid == True:
            game_board.append(group)
        else:
            #if the group isnt valid dont register it
            app.info("Invalid", "Incorrect group")
            group_num -=1
    #clear group
    group = []
    joker_button.destroy()
    finish_button.destroy()
    text_board, board_title, text_hand, hand_title, created_board_text, created_hand_text, final_title, text_final, text_final_hand, final_title_hand = print_groups(game_board, group_num, hand, created_board_text, created_hand_text, 0, 0)
    #clear all buttons
    for button in list(buttonboard.children):
        button.destroy()
    buttonboard.destroy()
    newgroup = PushButton(app, command =lambda: new_group(game_board, group_num, complete_button, created_hand_text, created_board_text, newgroup, text_board, board_title, text_hand, hand_title), text="New group")
    newgroup.align = "bottom"
    complete_button = PushButton(app, command=lambda: complete_stage(hand, game_board, complete_button),  text="Completed hand?")
    complete_button.align = "bottom"
    
def group_check(group):
    #sort into order
    if 999 not in group:
        group.sort()
    #check all tiles
    if len(group) < 3:
        return False
    else:
        for tile in range(len(group) - 1):
            #if they are numerically next to each other
            if group[tile] + 1 != group[tile + 1] and (group[tile + 1] != 999 and group[tile] != 999):
                for tile in range(len(group) - 1):
                    #if they are the different colours
                    if group[tile] % 100 != group[tile + 1] % 100 and (group[tile + 1] != 999 and group[tile] != 999):
                        return False
                return True
            if group[tile] == 999 and tile > 0:
                if not group[tile + 1] == group[tile - 1] + 2 and not group[tile - 1] % 100 == group[tile + 1] % 100:
                    return False
    return True

def print_groups(game_board, group_num, hand, created_board_text, created_hand_text, best_board, remaining_hand):
    board_title = 0
    text_board = 0
    hand_title = 0
    text_hand = 0
    final_title = 0
    text_final = 0
    final_title_hand = 0
    text_final_hand = 0
    if stage == 0:
        board_title = Text(app, "Game Board")
        tile_board_text = {}
        text_board = Box(app, layout="grid")
        for groups in range(group_num):
            for tiles in range(len(game_board[groups])):
                if game_board[groups][tiles] == 999:
                    tile_board_text[groups, tiles] = Text(text_board, text = ":)", grid = [tiles, groups])
                else:
                    tile_board_text[groups, tiles] = Text(text_board, text = (game_board[groups][tiles] % 100), grid = [tiles, groups])
                    if game_board[groups][tiles] // 100 == 1:
                        tile_board_text[groups, tiles].bg = "green"
                    elif game_board[groups][tiles] // 100 == 2:
                        tile_board_text[groups, tiles].bg = "yellow"
                    elif game_board[groups][tiles] // 100 == 3:
                        tile_board_text[groups, tiles].bg = "blue"
                    elif game_board[groups][tiles] // 100 == 4:
                        tile_board_text[groups, tiles].bg = "red"
        created_board_text = True
    elif stage == 1:
        hand_title = Text(app, "Player Hand")
        tile_hand_text = {}
        text_hand = Box(app, layout="grid")
        for tiles in range(len(hand)):
            if hand[tiles] == 999:
                tile_hand_text[tiles] = Text(text_hand, text = ":)", grid = [tiles, 0])
            else:
                tile_hand_text[tiles] = Text(text_hand, text = (hand[tiles] % 100), grid = [tiles, 0])
                if hand[tiles] // 100 == 1:
                    tile_hand_text[tiles].bg = "green"
                elif hand[tiles] // 100 == 2:
                    tile_hand_text[tiles].bg = "yellow"
                elif hand[tiles] // 100 == 3:
                    tile_hand_text[tiles].bg = "blue"
                elif hand[tiles] // 100 == 4:
                    tile_hand_text[tiles].bg = "red"
        created_hand_text = True
    elif stage == 2:
        final_title = Text(app, "Changed Board")
        tile_final_text = {}
        text_final = Box(app, layout="grid")
        for groups in range(len(best_board)):
            for tiles in range(len(best_board[groups])):
                if best_board[groups][tiles] == 999:
                    tile_final_text[groups, tiles] = Text(text_final, text = ":)", grid = [tiles, groups])
                else:
                    tile_final_text[groups, tiles] = Text(text_final, text = (best_board[groups][tiles] % 100), grid = [tiles, groups])
                    if best_board[groups][tiles] // 100 == 1:
                        tile_final_text[groups, tiles].bg = "green"
                    elif best_board[groups][tiles] // 100 == 2:
                        tile_final_text[groups, tiles].bg = "yellow"
                    elif best_board[groups][tiles] // 100 == 3:
                        tile_final_text[groups, tiles].bg = "blue"
                    elif best_board[groups][tiles] // 100 == 4:
                        tile_final_text[groups, tiles].bg = "red"
                        
        final_title_hand = Text(app, "Changed Hand")
        hand_final_text = {}
        text_final_hand = Box(app, layout="grid")
        for tiles in range(len(remaining_hand)):
            if remaining_hand[tiles] == 999:
                hand_final_text[groups, tiles] = Text(text_hand, text = ":)", grid = [tiles, 0])
            else:
                hand_final_text[tiles] = Text(text_hand, text = (hand[tiles] % 100), grid = [tiles, 0])
                if remaining_hand[tiles] // 100 == 1:
                    hand_final_text[tiles].bg = "green"
                elif remaining_hand[tiles] // 100 == 2:
                    hand_final_text[tiles].bg = "yellow"
                elif remaining_hand[tiles] // 100 == 3:
                    hand_final_text[tiles].bg = "blue"
                elif remaining_hand[tiles] // 100 == 4:
                    hand_final_text[tiles].bg = "red"
    return text_board, board_title, text_hand, hand_title, created_board_text, created_hand_text, final_title, text_final, text_final_hand, final_title_hand 
        
def complete_stage(hand, game_board, complete_button):
    global stage
    if app.yesno("Done?", "Have you input all tiles?"):
        if stage == 0:
            stage = 1
        elif stage == 1:
            stage = 2
            print(game_board, hand)
            new_board, new_hand = solver(game_board, hand)
            #confirmation to make sure the best move has been found and nothing else can be simplified
            new_board, new_hand = solver(new_board, new_hand)
            best_board, remaining_hand = rearranger(new_board, new_hand)
            text_board, board_title, text_hand, hand_title, created_board_text, created_hand_text, final_title, text_final, text_final_hand, final_title_hand = print_groups(0, 0,0, False, False, best_board, remaining_hand)
            print(best_board, remaining_hand)
        complete_button.destroy()
    else:
        app.error("Ok", "Cancelling")
    
def solver(board, hand):
    #if the tile is a joker, check whether it can be replaced or taken to use
    board, hand = remove_group_jokers(board, hand)
    #sets the groups that the numbers will be added to
    jokers = 0
    if 999 in hand:
        for tile in hand:
            if tile == 999:
              hand.remove(tile)
              jokers +=1
    new_board = []
    changed_board = board.copy()
    new_hand = hand.copy()
    counter_hand = 0
    #for every tile in the hand list
    while counter_hand < len(hand):
        tile_moved = False
        tile = hand[counter_hand]
        group_num = -1
        counter_group = 0
        #for every group of tiles on the board
        while counter_group < len(board) and tile_moved == False:
            group_num +=1
            group = board[group_num]
            #checks only groups that are the same colour
            if (board[group_num][0] // 100) == (tile // 100):
                counter_tile = 0
                #for all the tiles in each group
                while counter_tile < len(group) and tile_moved == False:
                    group_tile = group[counter_tile]
                    #index number of tile selected
                    index_group_tile = group.index(group_tile)
                    #checks if the tile is equal to one in the group
                    if tile == board[group_num][index_group_tile]:
                        #if it is check whether the group is long enough to be split
                        if index_group_tile >= 2 - jokers and (len(group) - index_group_tile) >= 3 - jokers:
                            #splits the group into two and adds the tile
                            new_board, new_hand, tile_moved, changed_board, jokers = split(group, board, group_num, new_board, new_hand, tile_moved, tile, index_group_tile, changed_board, jokers)
                    #checks whether each tile in the group connects to the tile in the users hand
                    elif counter_tile == 0:
                        if ((tile + 1) == board[group_num][index_group_tile]) or (jokers > 0 and (tile + 2) == board[group_num][index_group_tile]):
                            new_board, new_hand, tile_moved, changed_board, jokers = make_new_groups(group, board, group_num, new_board, new_hand, tile_moved, tile, changed_board, jokers)
                    #checks if the tile can go on the end
                    elif counter_tile == (len(group) - 1):
                        if board[group_num][index_group_tile] == 999:
                            if (tile - 2) == board[group_num][index_group_tile - 1] or (jokers > 0 and (tile - 2) == board[group_num][index_group_tile]):
                                new_board, new_hand, tile_moved, changed_board, jokers = make_new_groups(group, board, group_num, new_board, new_hand, tile_moved, tile, changed_board, jokers)

                        else:
                            if (tile - 1) == board[group_num][index_group_tile] or (jokers > 0 and (tile - 2) == board[group_num][index_group_tile]):
                                #makes the new groups
                                new_board, new_hand, tile_moved, changed_board, jokers = make_new_groups(group, board, group_num, new_board, new_hand, tile_moved, tile, changed_board, jokers)
                    counter_tile += 1
            #checks groups that are same number
            elif (board[group_num][0] % 100) == (tile % 100):
                counter_tile = 0
                #for all the tiles in each group
                while counter_tile < len(group) and tile_moved == False:
                    group_tile = group[counter_tile]
                    #index number of tile selected
                    index_group_tile = group.index(group_tile)
                    #checks whether each tile in the group connects to the tile in the users hand
                    if (tile % 100) == (board[group_num][index_group_tile] % 100) and tile != board[group_num][index_group_tile] and tile not in board[group_num]:
                        #makes the new groups
                        new_board, new_hand, tile_moved, changed_board, jokers = make_new_groups(group, board, group_num, new_board, new_hand, tile_moved, tile, changed_board, jokers)
                    counter_tile += 1
            counter_group += 1
        counter_hand += 1
    #adds all the unchanged groups to the newgroup 
    new_board = add_untouched_board(new_board, board, changed_board)
    while jokers > 0:
        new_hand.append(999)
        jokers -=1
    #checks whether it works
    for group in new_board:
        if not group_check(group):
            return board, hand
    return new_board, new_hand


def remove_group_jokers(board, hand):
    for group in board:
        for tile in group:
            #if the tile is a joker, check whether it can be replaced or taken to use
            if tile == 999:
                index_tile = group.index(tile)
                #makes sure it doesnt overshoot the group
                if index_tile != len(group)-1:
                    #checks whether the joker can be replaced by the tile in the users hand
                    if group[index_tile+1] == group[index_tile-1] + 2:
                        if (group[index_tile+1] - 1) in hand:
                            #eplaces the tile from the users hand with the board and adds the joker to the users hand for use
                            hand.remove((group[index_tile+1] - 1))
                            hand.append(999)
                            group.insert(index_tile, group[index_tile+1] - 1)
                            group.remove(tile)
                    #checks whether the tile is in a run of 4 of the same number
                    if group[index_tile+1] % 100 == group[index_tile-1] % 100 and len(group) == 4:
                        #removes the joker from the run and adds it to the users hand for use
                        group.remove(999)
                        hand.append(999)
                    #checks whether he tile is in a run of 3 of the same number
                    if group[index_tile+1] % 100 == group[index_tile-1] % 100 and len(group) == 3:
                        which_tile = -300
                        while which_tile < 400:
                            if (group[index_tile+1] + which_tile) in hand and group[index_tile+1] + 100 != group[index_tile-1] % 100 and (group[index_tile+1] + which_tile) not in group:
                                hand.remove((group[index_tile+1]))
                                hand.append(999)
                                group.remove(tile)
                                group.insert(index_tile, group[index_tile+1] + 100)
                            which_tile +=100
                    #checks whether the joker is in the middle of a run 7 or longer
                    if index_tile > 2 and (len(group) - index_tile) > 3:
                        #removes the joker from the run and adds it to the users hand for use
                        group.remove(999)
                        hand.append(999)
                        updated_group_part = []
                        updated_group =[]
                        appending_index = 0       
                        #splits the group into 2
                        while appending_index <= index_tile:
                            updated_group_part.append(group[appending_index])
                            appending_index +=1
                        updated_group.append(updated_group_part)
                        updated_group_part = []
                        while appending_index < len(group):
                            updated_group_part.append(board[group_num][appending_index])
                            appending_index +=1
                        updated_group.append(updated_group_part)
                        group = updated_group
                    #check if the joker is on the end of the group
                    if index_tile >= 3 and index_tile == len(group) - 1:
                        #removes the joker from the run and adds it to the users hand for use
                        group.remove(999)
                        hand.append(999)
                    #checks if the joker is on the start
                    if index_tile == 0 and len(group) > 3:
                        #removes the joker from the run and adds it to the users hand for use
                        group.remove(999)
                        hand.append(999)
                        
    return board, hand
                    

def add_untouched_board(new_board, board, changed_board):
    for group in changed_board:
        counter = 0
        find_board_index = board.index(group)
        #checks all the groups in the changed board for whether they are still like the original and adds the unchanged ones
        while counter < len(board):
            if group == board[counter]:
                #makes sure the order is still the same
                new_board.insert(find_board_index, group)
            counter += 1
    return new_board
        
def split(group, board, group_num, new_board, new_hand, tile_moved, tile, index_group_tile, changed_board, jokers):
    new_group_list = []
    new_group = []
    appending_index = 0       
    #make two groups of tiles and check them
    while appending_index <= index_group_tile:
        new_group.append(board[group_num][appending_index])
        appending_index +=1
    if len(new_group) < 3:
        new_group.append(999)
        jokers -=1
    new_group_list.append(new_group)
    new_group = []
    new_group.append(tile)
    while appending_index < len(group):
        new_group.append(board[group_num][appending_index])
        appending_index +=1
    if len(new_group) < 3:
        new_group.append(999)
        jokers -=1
    new_group_list.append(new_group)
    newgroup = []
    #check whether both groups are good and append them
    if group_check(new_group_list[0]) and group_check(new_group_list[1]):
        new_board.append(new_group_list[0])
        new_board.append(new_group_list[1])
        new_hand.remove(tile)
        tile_moved = True
        #makes sure that only the correct groups are in the variables so there are no repeat groups
        for group in new_board:
            if group == board[group_num]:
                new_board.remove(board[group_num])
        for group in changed_board:
            if group == board[group_num]:
                changed_board.remove(board[group_num])
        for group in board:
            if group == board[group_num]:
                index_removed = board.index(board[group_num])
                board.remove(board[group_num])
                board.insert(index_removed, new_group)
    return new_board, new_hand, tile_moved, changed_board, jokers
        
def make_new_groups(group, board, group_num, new_board, new_hand, tile_moved, tile, changed_board, jokers):
    new_group = []
    if 999 in group:
        for joker_tile in group:
            if joker_tile == 999:
              group.remove(joker_tile)
              jokers +=1
    appending_index = 0
    new_group.append(tile)
    #makes the new group in the correct order
    while appending_index < len(group):
        new_group.append(board[group_num][appending_index])
        appending_index +=1 
    new_group.sort()
    joker_moved = False
    dont_recheck = 0
    if new_group[0] % 100 != new_group[1] % 100:
        #checks for jokers
        for joker_check in range(len(new_group) - 1):
            if new_group[joker_check] + 1 != new_group[joker_check + 1] and dont_recheck <=0:
                new_group.insert(joker_check + 1, 999)
                jokers -=1
                dont_recheck = 2
            dont_recheck -=1
    #checks the newly created group is correct
    if group_check(new_group):
        new_board.append(new_group)
        new_hand.remove(tile)
        #makes sure that only the correct groups are in the variables so there are no repeat groups
        for group in new_board:
            if group == board[group_num]:
                new_board.remove(board[group_num])
        for group in changed_board:
            if group == board[group_num]:
                changed_board.remove(board[group_num])
        for group in board:
            if group == board[group_num]:
                index_removed = board.index(board[group_num])
                board.remove(board[group_num])

                board.insert(index_removed, new_group)
    new_group = []
    return new_board, new_hand, tile_moved, changed_board, jokers
                    

def rearranger(new_board, new_hand):
    start_board = new_board.copy()
    start_hand = new_hand.copy()
    #finds all the tiles that can be moved
    moveable_tiles = find_moveable_tiles(new_board)
    possible_boards = []
    board_counter = 0
    least_tally = 100000000
    solution_counter = 0
    while board_counter < len(moveable_tiles):
        #finds all unique boards
        boards, unused_tiles = solver(new_board, moveable_tiles[board_counter])
        if boards not in possible_boards:
            possible_boards.append([row[:] for row in boards])
        board_counter +=1
    #finds which one gets rid of the most tiles
    while solution_counter < len(possible_boards):
        board_solution, possible_hand = solver(possible_boards[solution_counter], new_hand)
        tile_tally = 0
        for tile in possible_hand:
            tile_tally += (tile % 100)
        #makes sure the lowest value of tiles added up remains
        if tile_tally < least_tally:
            least_tally = tile_tally
            best_solution = solution_counter
        solution_counter +=1
    #gets rid of any duplicate tiles after they were moved
    best_board, remaining_hand = remove_moved_tiles(start_board, possible_boards[best_solution], start_hand)
    return best_board, remaining_hand

def find_moveable_tiles(new_board):
    moveable_tiles = []
    moveable_tiles_group = []
    for group in new_board:
        moveable_tiles_group = []
        #if the run is longer than 3 tiles can be moved
        if len(group) > 3:
            #if the group is the same numbers they can be moved more
            if (group[0] % 100) == (group[1] % 100) and (group[1] % 100) == (group[2] % 100):
                appending_index = 0
                while appending_index < len(group):
                    #adds them to a list
                    moveable_tiles.append([group[appending_index]])
                    appending_index +=1
            else:
                #for the runs, appends the start and the end of them
                amount_takeable_end = len(group) - 3
                amount_takeable_beginning = amount_takeable_end - 1
                while amount_takeable_end >= 1:
                    moveable_tiles_group.append(group[len(group)- amount_takeable_end])
                    amount_takeable_end -= 1
                moveable_tiles.append(moveable_tiles_group)
                moveable_tiles_group = []
                while amount_takeable_beginning >= 0:
                    moveable_tiles_group.append(group[0 + amount_takeable_beginning])
                    amount_takeable_beginning -= 1
                moveable_tiles.append(moveable_tiles_group)
    #makes sure no jokers are in the moveable tiles
    for move_group in moveable_tiles:
        if 999 in move_group:
            move_group.remove(999)
    return moveable_tiles

def remove_moved_tiles(original_board, changed_board, final_hand):
    counter = 0
    #gets rid of any duplicate tiles after they were moved
    while counter < len(original_board):
        #while the groups are different
        if original_board[counter] != changed_board[counter]:
            for tile in changed_board[counter]:
                #find which tile is different
                if tile not in original_board[counter]:
                    counter_for_removing = 0
                    #checks the other groups
                    while counter_for_removing != counter and counter_for_removing < len(changed_board):
                        #removes the tiles
                        if tile in changed_board[counter_for_removing]:
                            changed_board[counter_for_removing].remove(tile)
                            counter_for_removing = len(changed_board)
                        counter_for_removing +=1
                    #skips over the missed group
                    counter_for_removing +=1
                    while counter_for_removing != counter and counter_for_removing < len(changed_board):
                        if tile in changed_board[counter_for_removing] and tile not in final_hand:
                            #removes the tile
                            changed_board[counter_for_removing].remove(tile)
                            if not group_check(changed_board[counter_for_removing]):
                                changed_board[counter_for_removing].append(tile)
                            else:
                                counter_for_removing = len(changed_board)
                        counter_for_removing +=1
            counter_for_hand = 0
            #removes the tiles that have been put in the board from the hand
            while counter_for_hand < len(changed_board):
                for final_hand_tiles in final_hand:
                    if final_hand_tiles in changed_board[counter_for_hand] and final_hand_tiles != 999:
                        final_hand.remove(final_hand_tiles)
                        counter_for_hand = -1
                counter_for_hand +=1
        counter+=1
    return changed_board, final_hand            

    
    

                        
                        
    
#main
#load gui window
app = App("Rummikub Solver", width=800, height=800)
#set that the board and hand text hasnt yet been created, so that they know to create them
#what stage of the game are we in
#var = {"stage": 0, "hand": [], "group_num": 0, "complete_button": 0, "created_board_text": False, "created_hand_text": False}
stage = 0
group_num = 0
hand = []
complete_button = 0
created_board_text = False
created_hand_text = False
#create the board and hand lists
game_board = []
#make the window look right
app.bg = "White"
title_text = Text(app, "Rummikub Solver")
title_text.text_size = 20
#make a button to create a new group of tiles
newgroup = PushButton(app, command =lambda: new_group(game_board, group_num, complete_button, created_hand_text, created_board_text, newgroup, 0, 0, 0, 0), text="New group")
newgroup.align = "bottom"
#show the gui
app.display

