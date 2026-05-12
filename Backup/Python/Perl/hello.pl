sub reverse{
 my ($var) = @_;
 my $tempp =0;

 while($var>0){
    $temp = $var % 10;
    $tempp = $tempp * 10 + $temp;
    $var = int($var/10);
 }

 return $tempp;
}

print "Enter a number: ";
my $rev=<STDIN>;
chomp($rev);
my $rever = reverse($rev);
print "Reverse number is : $rever";
