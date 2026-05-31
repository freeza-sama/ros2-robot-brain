import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
from std_msgs.msg import String


class decisionNode(Node):
    def __init__(self):
        super().__init__("receiver_node")
        self.val = 0.0
        self.dist_subs = self.create_subscription(
            Float64,"/distance",self.subs_callback,10)
        self.subs_string = self.create_publisher(String,"/cmd",10)
        self.create_timer(0.5,self.msg_func)
        
    def subs_callback(self,msg:Float64):
        self.val = msg.data
    def msg_func(self):
        dist = self.val
        msg = String()
        if dist > 2.0:
            msg.data = ("FORWARD")
        elif dist < 1.0:
             msg.data = ("STOP")
        else:
             msg.data = ("SLOW")
        
        self.subs_string.publish(msg)

def main(args=None):
    rclpy.init(args=args)
    node = decisionNode()
    rclpy.spin(node)
    rclpy.shutdown()

    
