#!/usr/bin/env python3
"""Frozen 258/259 model, replacing only the proved sync-tail predicate."""
import os
import sys
import worlds
from reference import install

prior = worlds.previous.prior.model
install(prior.reviewer_259.adapter.reference, os.environ.get('FAST264_MUTATION', ''))
if __name__ == '__main__':
    sys.exit(prior.main())
