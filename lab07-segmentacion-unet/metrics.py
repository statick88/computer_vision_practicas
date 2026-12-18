# start snippet metrics
def metrics_from_confusion(conf, class_names, verbose=True):
    conf = conf.float()
    inter = conf.diag()
    union = conf.sum(0) + conf.sum(1) - inter
    iou = inter / union.clamp(min=1)
    dice = 2 * inter / (conf.sum(0) + conf.sum(1)).clamp(min=1)
    if verbose:
        rows = [f"{i} {n:<10} IoU={iou[i]:.3f} Dice={dice[i]:.3f}" for i, n in enumerate(class_names)]
        print("\n".join(rows))
    return iou, iou.mean().item()
# end snippet metrics
