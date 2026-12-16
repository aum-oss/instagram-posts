# ------------------------------------------------------------ execução
if __name__ == '__main__':
    mode = sys.argv[1] if len(sys.argv) > 1 else 'preview'
    if mode == 'preview':
        os.makedirs('/home/claude/poon3d/prev', exist_ok=True)
        for t in [float(x) for x in sys.argv[2].split(',')]:
            S.frame_set(int(F(t)))
            S.render.filepath = '/home/claude/poon3d/prev/t%05.1f.png' % t
            bpy.ops.render.render(write_still=True)
    elif mode == 'render':
        a, b = int(sys.argv[2]), int(sys.argv[3])
        os.makedirs('/home/claude/poon3d/frames', exist_ok=True)
        for f in range(a, b + 1):
            out = '/home/claude/poon3d/frames/%05d.png' % f
            if os.path.exists(out): continue
            S.frame_set(f); S.render.filepath = out + '.tmp.png'
            bpy.ops.render.render(write_still=True)
            os.rename(out + '.tmp.png', out)
