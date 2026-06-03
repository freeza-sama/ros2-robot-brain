import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from my_msgs.action import Mission
import time

class countserver(Node):
    def __init__(self):
        super().__init__("count_server")
        self.action_serv = ActionServer(self,
            Mission,"/count",self.clbk
        )

    def clbk(self,goal_handle):
        countfrom = goal_handle.request.countdown_from
        name = goal_handle.request.mission_name
        t = 0
        if goal_handle.request.countdown_from > 10:
            goal_handle.abort()
            return Mission.Result()
        for i in range(countfrom,0,-1):
            feedback = Mission.Feedback()
            feedback.count = i 
            feedback.status = "still counting..."
            goal_handle.publish_feedback(feedback)
            time.sleep(1.0)
            t+=1


        res = Mission.Result()

        res.outcome = "Mission success"
        res.time_taken = float(t)
        goal_handle.succeed()
        return res
    
def main(args=None):
    rclpy.init(args=args)
    node = countserver()
    rclpy.spin(node)
    rclpy.shutdown()


