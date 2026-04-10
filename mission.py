import asyncio

from mavsdk import System  

from mavsdk import offboard import VelocityNedYaw

async def main():
    drone = System()
    
    await drone.connect(system_address = "udp://:14540")
    
    async for connection in drone.core.connection_state():#use for loop to check constantly for connections
            if connection.is_connected:
                print("Yup. Connected")
                break#break from the for loop once drone is connected
            else:
                print("not connected")
                continue# continue the for loop
            
    await drone.action.arm() # arm the drone
    
    await drone.action.takeoff() # take off for summer break    
    
    move_left = VelocityNedYaw(0,-5,0,0)
    
    await drone.offboard.set_position_body(move_left)
    
    await drone.offboard.start()
    
    
    await asyncio.sleep(5)
    
    
    await drone.action.land()
    print("yoyoyo we landed in a new world")
        
    
    