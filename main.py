def on_button_multiplayer_a_pressed(player2):
    music.play(music.create_song(hex("""
            00780004081100
            """)),
        music.PlaybackMode.UNTIL_DONE)
    game.splash("Press (A) when everyone is", "ready to start the game")
mp.on_button_event(mp.MultiplayerButton.A,
    ControllerButtonEvent.PRESSED,
    on_button_multiplayer_a_pressed)

def on_controller_connected(thisPlayer):
    pizza.set_players_with(characters,
        mp.get_player_property(thisPlayer, mp.PlayerProperty.NUMBER))
mp.on_controller_event(ControllerEvent.CONNECTED, on_controller_connected)

def on_on_overlap(sprite, otherSprite):
    sprites.destroy(otherSprite, effects.disintegrate, 100)
    mp.change_player_state_by(mp.get_player_by_sprite(sprite), MultiplayerState.score, 1)
sprites.on_overlap(SpriteKind.player, SpriteKind.projectile, on_on_overlap)

def on_on_overlap2(sprite2, otherSprite2):
    scene.camera_shake(4, 500)
    mp.change_player_state_by(mp.get_player_by_sprite(otherSprite2),
        MultiplayerState.score,
        -1)
    sprite2.set_kind(SpriteKind.player)
sprites.on_overlap(SpriteKind.enemy, SpriteKind.player, on_on_overlap2)

def on_on_score(thisPlayer2):
    game.game_over(True)
mp.on_score(20, on_on_score)

projectile: Sprite = None
characters: List[Image] = []
music.play(music.create_song(hex("""
        0078000408020403001c0001dc00690000045e0100040000000000000000000005640001040003060000000400012504001c00100500640000041e000004000000000000000000000000000a04000417000000040002242504000800031b222508000c000322242708001c000e050046006603320000040a002d000000640014000132000201000206000c001000012709010e02026400000403780000040a000301000000640001c80000040100000000640001640000040100000000fa0004af00000401c80000040a00019600000414000501006400140005010000002c0104dc00000401fa0000040a0001c8000004140005d0076400140005d0070000c800029001f40105c201f4010a0005900114001400039001000005c201f4010500058403050032000584030000fa00049001000005c201f4010500058403c80032000584030500640005840300009001049001000005c201f4010500058403c80064000584030500c8000584030000f40105ac0d000404a00f00000a0004ac0d2003010004a00f0000280004ac0d9001010004a00f0000280002d00700040408070f0064000408070000c80003c800c8000e7d00c80019000e64000f0032000e78000000fa00032c01c8000ee100c80019000ec8000f0032000edc000000fa0003f401c8000ea901c80019000e90010f0032000ea4010000fa0001c8000004014b000000c800012c01000401c8000000c8000190010004012c010000c80002c800000404c8000f0064000496000000c80002c2010004045e010f006400042c010000640002c409000404c4096400960004f6090000f40102b80b000404b80b64002c0104f40b0000f401022003000004200300040a000420030000ea01029001000004900100040a000490010000900102d007000410d0076400960010d0070000c8000c000c000d000105100011000106
        """)),
    music.PlaybackMode.UNTIL_DONE)
scene.set_background_image(newpizzaassets.city)
characters = [newpizzaassets.red,
    newpizzaassets.blue,
    newpizzaassets.orange,
    newpizzaassets.green]
pizza.set_players_with(characters, 1)

def on_update_interval():
    global projectile
    projectile = sprites.create_projectile_from_side(img("""
            . . . . . . b b b b . . . . . .
            . . . . . . b 4 4 4 b . . . . .
            . . . . . . b b 4 4 4 b . . . .
            . . . . . b 4 b b b 4 4 b . . .
            . . . . b d 5 5 5 4 b 4 4 b . .
            . . . . b 3 2 3 5 5 4 e 4 4 b .
            . . . b d 2 2 2 5 7 5 4 e 4 4 e
            . . . b 5 3 2 3 5 5 5 5 e e e e
            . . b d 7 5 5 5 3 2 3 5 5 e e e
            . . b 5 5 5 5 5 2 2 2 5 5 d e e
            . b 3 2 3 5 7 5 3 2 3 5 d d e 4
            . b 2 2 2 5 5 5 5 5 5 d d e 4 .
            b d 3 2 d 5 5 5 d d d 4 4 . . .
            b 5 5 5 5 d d 4 4 4 4 . . . . .
            4 d d d 4 4 4 . . . . . . . . .
            4 4 4 4 . . . . . . . . . . . .
            """),
        randint(-100, 100),
        randint(-100, 100))
game.on_update_interval(500, on_update_interval)
