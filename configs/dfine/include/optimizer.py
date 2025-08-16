use_amp=False
use_ema=False
ema=dict(
  type='ModelEMA',
  decay=0.9999,
  warmups=1000,
  start=0
)

epochs=72
clip_max_norm=0.1


optimizer=dict(
    type='AdamW',
    params=[
        dict(
            params='^(?=.*backbone)(?!.*norm).*$',
            lr=0.0000125
       ),
        dict(
            params='^(?=.*backbone)(?=.*norm|bn).*$',
            lr=0.0000125,
            weight_decay=0.
       ),
        dict(
            params='^(?=.*(?:encoder|decoder))(?=.*(?:norm|bn)).*$',
            weight_decay=0.
        )
    ],
    lr=0.000125,#0.00025,
    betas=[0.9, 0.999],
    weight_decay=0.000125
)

# lr_scheduler=dict(
#   type='MultiStepLR',
#   milestones=[500],
#   gamma=0.1,
# )

lr_scheduler=dict(
  type='MultiStepLR',
  milestones=[500],
  gamma=0.1,
)

    # def __init__(
    #     self,
    #     optimizer: Optimizer,
    #     milestones: Iterable[int],
    #     gamma=0.1,
    #     last_epoch=-1,
    #     verbose="deprecated",
    # ):  # noqa: D107
    #     self.milestones = Counter(milestones)
    #     self.gamma = gamma
    #     super().__init__(optimizer, last_epoch, verbose)

# lr_scheduler=dict(
#   type='PolynomialLR',
#   # last_epoch=7,
#   total_iters=50,
#   power=0.9,
# )

    # def __init__(
    #     self,
    #     optimizer: Optimizer,
    #     total_iters=5,
    #     power=1.0,
    #     last_epoch=-1,
    #     verbose="deprecated",
    # ):  # noqa: D107
    #     self.total_iters = total_iters
    #     self.power = power
    #     super().__init__(optimizer, last_epoch, verbose)

lr_warmup_scheduler=dict(
  type='LinearWarmup',
  warmup_duration=500
)
