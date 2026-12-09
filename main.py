# dog-yelp: one dog Yelp review, written to entry.txt.
import os

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    review = "★★★★★ The Vacuum Cleaner: Loud yellow monster roars and eats invisible carpet ghosts, so I must bravely bark it to death every single afternoon."
    with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
        f.write(review)

if __name__ == '__main__':
    main()
