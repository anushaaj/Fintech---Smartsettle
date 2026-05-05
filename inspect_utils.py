import utils
print('utils file', utils.__file__)
print('dir', dir(utils))
print('CHANNELS in dir', 'CHANNELS' in dir(utils))
print('CHANNELS attr', getattr(utils,'CHANNELS','missing'))
