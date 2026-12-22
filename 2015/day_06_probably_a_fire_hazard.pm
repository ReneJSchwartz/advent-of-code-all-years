use 5.38.2;

# Day 1: Probably a Fire Hazard
# Part 1
# There's a million lights in a grid. After areas are turned on and off 
# count how many are on.

# assuming 2d array but instead an associative array.
my %lights;

for (my $i = 0; $i < 999 + 1; $i++) {
    $lights{"$i"} = ("D 1000");
}

## turn on every light
## toggle first lights
## turn off middle four lights
# my $lighting_instructions = "turn on 0,0 through 999,999
# toggle 0,0 through 999,0
# turn off 499,499 through 500,500";
my $lighting_instructions = "turn on 499,499 through 500,500";

my $light = 'L';
my $darkness = 'D';



for (split(/\n/, $lighting_instructions))
{
    my @on = $_ =~ /on/g;
    my @nums = $_ =~ /\d+/g;


    my $row_start = @nums[0];
    my $row_end = @nums[2];
    my $change_from = @nums[1];
    my $change_to = @nums[3];
    my $to_insert = ($change_to - 0) - ($change_from - 0) + 1;
    say $to_insert;

    if (scalar(@on))
    {
        for my $i ($row_start..$row_end)
        {
            my @new_instructions = ();
            my @instructions = $lights{$i};
            for my $inst (@instructions) {
                say $inst;

            }
        }
        # for (my $i = $row_start; $i < $row_end + 1; $i++) {
        #     my $index = 0;
        #     my $recreation_cur_index = 0;
        #     my $insertion_remaining = 0;
        #     
        #     # while (index < 1000)
        #     # {
                
        #     # }
        #     say @instructions;
        # }
    }
    my @off = $_ =~ /off/g;
    if (scalar(@off))
    {
        say "$_"
    }
    my @toggle = $_ =~ /toggle/g;
    if (scalar(@toggle))
    {
        say "$_"
    }

}