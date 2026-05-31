import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Float64
from std_msgs.msg import String

class loggerNode(Node):
    def __init__(self):
        super().__init__("logger_node")
        self.dist_subs = self.create_subscription(
            Float64,"/distance",self.dist,10
        )
        self.distance = 0.0
        self.commun = ""
        self.command = self.create_subscription(
            String,"/cmd",self.comms,10
        )
        self.create_timer(0.5,self.final_call)

    def dist(self,msg:Float64):
        self.distance = msg.data

    def comms(self,msg:String):
        self.commun = msg.data

    def final_call(self):
        self.get_logger().info(f"Distance: {self.distance} | Command: {self.commun}")

def main(args=None):
    rclpy.init(args=args)
    node = loggerNode()
    rclpy.spin(node)
    rclpy.shutdown()

    

    