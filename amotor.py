import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import String

class motorNode(Node):
    def __init__(self):
        super().__init__("motor_node")
        self.subs_info = self.create_subscription(
            String,"/cmd",self.subs_callback,10
        )
        self.action_pubs = self.create_publisher(
            Twist,"/turtle1/cmd_vel",10
        )
        self.vel_param = 1.0
        self.vel_slow_param = 0.3
        self.ang_param = 0.0
    def subs_callback(self,msg:String):
        value = msg.data
        cmd = Twist()
        if value == "FORWARD":
            cmd.linear.x = self.vel_param
            self.action_pubs.publish(cmd)
        elif value == "SLOW":
            cmd.linear.x = self.vel_slow_param
            self.action_pubs.publish(cmd)
        else:
            cmd.linear.x = 0.0
            self.action_pubs.publish(cmd)

def main(args=None):
    rclpy.init(args=args)
    node = motorNode()
    rclpy.spin(node)
    rclpy.shutdown()
