def run(speed=10.0, obstacle=60.0, offset=1.5, show=False):
    x, y, t, dt = 0.0, offset, 0.0, 0.1
    brake = 4.0    # deceleration (m/s2)
    margin = 5.0   # safety distance (m)
    step = 0
    braking = False

    while speed > 0 and x < obstacle:
        distance = obstacle - x
        if distance <= speed**2 / (2 * brake) + margin:
            braking = True
        if braking:
            speed = max(0.0, speed - brake * dt)

        y -= 0.8 * y * dt   # steer back to lane center
        x += speed * dt
        t += dt
        step += 1

        if show and step % 5 == 0:
            state = "BRAKE" if braking else "DRIVE"
            print(f"t={t:4.1f}s  x={x:5.1f}m  "
                  f"v={speed:4.1f}m/s  lane={y:4.2f}m  {state}")

    return {"success": x < obstacle, "gap": obstacle - x}


if __name__ == "__main__":
    result = run(show=True)
    print(result)