def fcurves(idb):
    ad = idb.animation_data
    if not ad or not ad.action: return []
    act = ad.action
    if hasattr(act, 'fcurves'):
        try: return list(act.fcurves)
        except Exception: pass
    out = []
    for ly in act.layers:
        for st in ly.strips:
            for cb in st.channelbags: out += list(cb.fcurves)
    return out
def set_interp(obj_or_data, kind='BEZIER'):
    for fc in fcurves(obj_or_data):
        for kp in fc.keyframe_points: kp.interpolation = kind

