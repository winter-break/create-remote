import asyncio

from mavsdk import System  

# from mavsdk import offboard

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
    
    await drone.action.takeoff() # take off for spring break    
    
    await asyncio.sleep(5)
    
    await drone.offboard.set_position_body(0,-5,0,0)
    
    try:
        await drone.offboard.start()
    except E as error:
        print("there's an error")
        await drone.action.land()
        return
    
    
    await drone.action.land()
    print("yoyoyo we landed in a new world")
    
if __name__ == "__main__":
    asyncio.run(main()) # run the main
    
    
    