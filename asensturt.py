import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
import random

class distanceNode(Node):
    def __init__(self):
        super().__init__("sensor_node")
        self.dist_pub = self.create_publisher(Float64,"/distance",10)
        self.create_timer(0.5,self.pub_callback)

    def pub_callback(self):
        msg = Float64()
        msg.data = random.uniform(0.2,5.0)
        self.dist_pub.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = distanceNode()
    rclpy.spin(node)
    rclpy.shutdown()

    
