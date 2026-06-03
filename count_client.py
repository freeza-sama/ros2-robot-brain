import rclpy
from rclpy.node import Node
from my_msgs.action import Mission
from rclpy.action import ActionClient

class countclient(Node):
    def __init__(self):
        super().__init__("count_client")
        self.act_cli = ActionClient(
            self,Mission,"/count"
        )
        self.get_logger().info("waiting for server...")
        self.act_cli.wait_for_server()

        goal = Mission.Goal()
        self.count_time = int(input("pls enter a num: "))
        self.name = str(input("pls enter a mission name: "))

        goal.countdown_from = self.count_time
        goal.mission_name = self.name

        self.act_cli.send_goal_async(
            goal,feedback_callback=self.feedbk_clbk
        ).add_done_callback(self.goal_response_clbk)

    def feedbk_clbk(self,feedback):
        count = feedback.feedback.count
        status = feedback.feedback.status

        self.get_logger().info(f"The count is {count} | Status: {status}")

    def goal_response_clbk(self,future):
        goal_handle = future.result()
        goal_handle.get_result_async().add_done_callback(self.result_clbk)

    def result_clbk(self,future):
        res = future.result().result
        outcome = res.outcome
        time = res.time_taken

        self.get_logger().info(f"The time_taken is: {time} | Status: {outcome}")

def main(args=None):
    rclpy.init(args=args)
    node = countclient()
    rclpy.spin(node)
    rclpy.shutdown()

