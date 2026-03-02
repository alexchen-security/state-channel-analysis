#!/usr/bin/env python3
"""Frontrunning simulation for state channel dispute resolution"""
import argparse
import time

def simulate_frontrun(block_time=12, challenge_period=86400, gap=1):
    """Simulate frontrunning window during dispute resolution"""
    window = gap * block_time
    print(f"Block time: {block_time}s")
    print(f"Challenge period: {challenge_period} blocks ({challenge_period * block_time / 3600:.1f}h)")
    print(f"Frontrun window: {window}s")
    print(f"Exploitable: {'YES' if window > 6 else 'NO'}")
    return window

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--block-time', type=int, default=12)
    parser.add_argument('--challenge', type=int, default=86400)
    args = parser.parse_args()
    simulate_frontrun(args.block_time, args.challenge)
