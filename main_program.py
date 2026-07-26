from Hyperlib_v1_7 import*
import Hyperlib_v1_7 as lib

async def my_mission():
    """Your main mission programming goes here"""
    global PArray
    hub.imu.ready()
    await OdomIni(0,0,90)  #dont forget this
    await FollowLineMM(150, MinSpeed=900, Stopping= False)
    await MoveToPoint(1080, 0, Stopping= False)
    await FollowLineMM(200, MinSpeed=400, Stopping= False)
    await SwingToPoint(900, 200, -1, Stopping= False)
    lib.PArray = [[900, 100], [700, 300], [200, 100]]
    await PurePursuit(MaxSpeed=800, Stopping= False)
    await SwingGyro(180, -1, Stopping= False, Forward= False)
    await FollowGyroToLine(180, Stopping= False)
    lib.odomY=77
    await MoveGyro(50, 180, MinSpeed=300)
    await TurnGyro(90, EarlyExit=1)
    await MoveToPoint(0,0, Forward= False)

run_task(my_mission())                                      #Run the concurrent programming
